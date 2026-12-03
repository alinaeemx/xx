#!/usr/bin/env python3
"""
Mirror https://docs.vervotech.com into Markdown for AI agents.

    python scripts/sync.py                                  # full sync into this repo
    python scripts/sync.py --only get-mappings-16383683e0   # print one page, write nothing

What it does
  1. Reads structure.yaml (the site's sidebar: sections, groups, pages, order).
  2. Checks the site's sitemap for pages not in structure.yaml -> saved to _unsorted/.
  3. Opens every page in headless Chromium (the site fills its parameter tables
     with JavaScript, so a plain HTTP fetch misses them) and converts it to Markdown.
  4. For sections with an OpenAPI spec, appends the exact parameters and schemas
     of the matching operation to each endpoint page, and lists spec operations
     that have no docs page in spec-only-endpoints.md.
  5. Writes index.md. Never touches AGENTS.md, overview.md or README.md.

Safety: if more than 10% of pages fail, nothing is written (exit code 1).
A page that fails in an otherwise good run keeps its previous version.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import httpx
import yaml
from bs4 import BeautifulSoup
from markdownify import markdownify
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
NAV_LINK_LIMIT = 40        # an element linking to this many doc pages is the sidebar
MIN_PAGE_CHARS = 200       # shorter output means the page did not render
MAX_FAILURE_RATE = 0.10
METHODS = ("get", "post", "put", "patch", "delete")
NOISE_LINES = {
    "Generate Code", "Run in Apidog", "Try it", "Try it out", "Copy", "Copied",
    "Built with", "Apidog", "Built with Apidog", "Powered by Apidog", "Ask AI",
    "Expand all", "Collapse all",
}


# ---------------------------------------------------------------- structure

@dataclass
class Page:
    slug: str
    title: str
    path: str                    # output path relative to repo root
    section: str = ""
    group: str | None = None     # endpoint group; None for guides
    section_dir: str = ""
    meta: dict = field(default_factory=dict)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def plan_pages(cfg: dict) -> list[Page]:
    pages = []
    for sec in cfg["sections"]:
        d = sec["dir"]
        for title, slug in (sec.get("guides") or {}).items():
            pages.append(Page(slug, title, f"{d}/guides/{slugify(title)}.md", sec["name"], None, d))
        for group, items in (sec.get("endpoints") or {}).items():
            for title, slug in items.items():
                pages.append(Page(slug, title, f"{d}/endpoints/{slugify(group)}/{slugify(title)}.md",
                                  sec["name"], group, d))
    return pages


def http_get(url: str) -> httpx.Response:
    r = httpx.get(url, timeout=60, follow_redirects=True)
    r.raise_for_status()
    return r


def sitemap_slugs(base: str) -> list[str]:
    xml = http_get(f"{base}/sitemap.xml").text
    urls = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml)
    return [u.rstrip("/").rsplit("/", 1)[-1] for u in urls if u.rstrip("/") != base]


def is_doc_page(slug: str) -> bool:
    """Guide (…m0) and endpoint (…e0) pages; schema pages (…d0, unica-…) are skipped."""
    return bool(re.search(r"\d+[me]0$", slug)) and not slug.startswith("unica-")


# ---------------------------------------------------------------- page -> markdown

EXTRACT_JS = r"""
(limit) => {
  const isDocLink = a => /-\d+[me]0\/?(#.*)?$/.test(a.getAttribute('href') || '');
  // 1. Remove the sidebar: the deepest elements linking to many doc pages.
  const heavy = [...document.querySelectorAll('body *')]
    .filter(e => [...e.querySelectorAll('a[href]')].filter(isDocLink).length >= limit);
  heavy.filter(e => !heavy.some(o => o !== e && e.contains(o))).forEach(e => e.remove());
  document.querySelectorAll('nav, [role=navigation], script, style, noscript, iframe')
    .forEach(e => e.remove());
  // 2. Code editors render one <div> per line; turn them into <pre><code>.
  document.querySelectorAll('.cm-editor, .CodeMirror, .monaco-editor').forEach(e => {
    const inner = e.querySelector('.cm-content, .view-lines');
    const cm5 = e.querySelectorAll('.CodeMirror-line');
    const text = inner ? inner.innerText
      : cm5.length ? [...cm5].map(l => l.innerText).join('\n') : e.innerText;
    const pre = document.createElement('pre');
    const code = document.createElement('code');
    code.textContent = text;
    pre.appendChild(code);
    e.replaceWith(pre);
  });
  const root = document.querySelector('main') || document.querySelector('article') || document.body;
  return root.innerHTML;
}
"""


def fetch_html(pg, url: str) -> str:
    pg.goto(url, wait_until="load", timeout=90_000)
    for wait in (lambda: pg.wait_for_selector("h1", timeout=20_000),
                 lambda: pg.wait_for_load_state("networkidle", timeout=15_000)):
        try:
            wait()
        except Exception:
            pass
    for btn in pg.get_by_text(re.compile(r"^\s*expand all\s*$", re.I)).all():
        try:
            btn.click(timeout=2_000)
        except Exception:
            pass
    pg.wait_for_timeout(500)
    return pg.evaluate(EXTRACT_JS, NAV_LINK_LIMIT)


def to_markdown(html: str, page: Page, base: str, slug_to_path: dict[str, str]) -> str:
    soup = BeautifulSoup(redact(html), "html.parser")
    here = os.path.dirname(page.path)
    for a in soup.find_all("a", href=True):
        href = a["href"]
        target = href.split("#")[0].rstrip("/").rsplit("/", 1)[-1]
        if (href.startswith("/") or href.startswith(base)) and target in slug_to_path:
            a["href"] = os.path.relpath(slug_to_path[target], start=here or ".").replace(os.sep, "/")
        elif href.startswith("/"):
            a["href"] = base + href
    for tag in soup.find_all(["button", "a"]):
        if tag.get_text(strip=True) in NOISE_LINES:
            tag.decompose()
    for img in soup.find_all("img", src=True):
        if img["src"].startswith("/"):
            img["src"] = base + img["src"]
    text = markdownify(str(soup), heading_style="ATX", bullets="-").replace("\u00a0", " ")
    lines = [ln.rstrip() for ln in text.splitlines()]
    lines = [ln for ln in lines if ln.strip() not in NOISE_LINES]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


SECRET_PATTERNS = [
    (re.compile(r"PMAK-[0-9a-fA-F]{24}-[0-9a-fA-F]{34}"), "[REDACTED]"),                      # Postman API key
    (re.compile(r"([?&](?:access_key|api_?key|apikey|token|key|secret)=)[^&\s)\"'>]+", re.I), r"\1[REDACTED]"),
    (re.compile(r"((?:apikey|api-key|x-api-key|authorization|accountId)\s*[:=]\s*['\"]?)"
                r"(?:Bearer\s+)?[A-Za-z0-9_\-.=+/]{16,}", re.I), r"\1[REDACTED]"),
]


def redact(text: str) -> str:
    """Docs examples sometimes contain real keys; never commit them."""
    for rx, repl in SECRET_PATTERNS:
        text = rx.sub(repl, text)
    return text


def summary_of(body: str) -> str:
    in_code = False
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or len(s) < 40 or s[0] in "#|-*>![" or s.startswith(("http", "curl")):
            continue
        s = re.sub(r"[*_`]", "", s)
        return s if len(s) <= 160 else s[:157].rsplit(" ", 1)[0] + "…"
    return ""


# ---------------------------------------------------------------- OpenAPI

class Spec:
    def __init__(self, data: dict, url: str):
        self.data = data
        host = re.match(r"https?://[^/]+", url).group(0)
        servers = data.get("servers") or [{"url": ""}]
        base = (servers[0].get("url") or "").rstrip("/")
        self.base = base if base.startswith("http") else host + base
        self.ops = [(m.upper(), p, item, op)
                    for p, item in (data.get("paths") or {}).items()
                    for m, op in item.items() if m in METHODS]
        self.used: set[tuple[str, str]] = set()
        self.expanded: set[str] = set()   # models already listed in the current operation

    # --- schema helpers
    def _lookup(self, ref: str) -> dict:
        node = self.data
        for part in ref.lstrip("#/").split("/"):
            node = node.get(part.replace("~1", "/").replace("~0", "~"), {})
        return node

    def deref(self, s) -> tuple[dict, str | None]:
        name = None
        while isinstance(s, dict) and "$ref" in s:
            name = s["$ref"].rsplit("/", 1)[-1]
            s = self._lookup(s["$ref"])
        return (s if isinstance(s, dict) else {}), name

    def merged(self, s: dict) -> dict:
        if "allOf" not in s:
            return s
        out = {"type": "object", "properties": {}, "required": []}
        for part in s["allOf"]:
            p = self.merged(self.deref(part)[0])
            out["properties"].update(p.get("properties") or {})
            out["required"] += p.get("required") or []
        out["properties"].update(s.get("properties") or {})
        return out

    def type_label(self, schema) -> str:
        s, name = self.deref(schema)
        s = self.merged(s)
        t = s.get("type") or ("object" if "properties" in s else "")
        if t == "array":
            label = f"array of {self.type_label(s.get('items', {}))}"
        elif s.get("additionalProperties") and isinstance(s["additionalProperties"], dict):
            label = f"map of {self.type_label(s['additionalProperties'])}"
        else:
            label = t or "any"
            if s.get("format"):
                label += f" ({s['format']})"
            if name:
                label = f"{name} ({label})"
        if s.get("nullable"):
            label += ", nullable"
        return label

    def describe(self, schema) -> str:
        s, _ = self.deref(schema)
        parts = [(schema.get("description") if isinstance(schema, dict) else "") or s.get("description") or ""]
        if s.get("enum"):
            parts.append("Allowed: " + ", ".join(f"`{v}`" for v in s["enum"]))
        if "default" in s:
            parts.append(f"Default: `{s['default']}`")
        for k in ("oneOf", "anyOf"):
            if k in s:
                parts.append(f"{k}: " + ", ".join(self.type_label(x) for x in s[k]))
        return " ".join(p.strip() for p in parts if p)

    def rows(self, schema, prefix="", depth=0, seen=()):
        s, name = self.deref(schema)
        if name:
            if name in seen or name in self.expanded:
                return
            self.expanded.add(name)
            seen = seen + (name,)
        s = self.merged(s)
        if s.get("type") == "array" and depth == 0 and not prefix:
            yield from self.rows(s.get("items", {}), "[].", depth + 1, seen)
            return
        required = set(s.get("required") or [])
        for key, sub in (s.get("properties") or {}).items():
            path = f"{prefix}{key}"
            inner, _ = self.deref(sub)
            model = self.deref(inner.get("items", {}))[1] if inner.get("type") == "array" else self.deref(sub)[1]
            desc = self.describe(sub)
            if model and model in self.expanded:
                desc = (desc + f" Fields: same as `{model}` above.").strip()
            yield path, self.type_label(sub), key in required, desc
            if depth >= 8:
                continue
            if inner.get("type") == "array":
                yield from self.rows(inner.get("items", {}), f"{path}[].", depth + 1, seen)
            else:
                yield from self.rows(sub, f"{path}.", depth + 1, seen)

    @staticmethod
    def cell(v) -> str:
        return str(v).replace("|", "\\|").replace("\n", " ").strip()

    def field_table(self, schema) -> list[str]:
        rows = list(self.rows(schema))
        if not rows:
            return [f"Type: `{self.type_label(schema)}`", ""]
        out = ["| Field | Type | Required | Description |", "|---|---|---|---|"]
        out += [f"| `{p}` | {self.cell(t)} | {'yes' if r else 'no'} | {self.cell(d)} |" for p, t, r, d in rows]
        return out + [""]

    @staticmethod
    def pick_content(content: dict) -> tuple[str, dict] | None:
        if not content:
            return None
        for ctype in ("application/json", "multipart/form-data", "application/x-www-form-urlencoded"):
            if ctype in content:
                return ctype, content[ctype]
        return next(iter(content.items()))

    # --- operations
    def render(self, method, path, item, op, heading="## API specification (from OpenAPI)") -> str:
        self.expanded = set()
        out = [heading, "", f"`{method} {self.base}{path}`", ""]
        if op.get("summary"):
            out += [f"**Summary:** {op['summary'].strip()}", ""]
        if op.get("description"):
            out += [op["description"].strip(), ""]
        if op.get("deprecated"):
            out += ["**Deprecated.**", ""]
        security = op.get("security", self.data.get("security")) or []
        schemes = (self.data.get("components") or {}).get("securitySchemes") or {}
        auth = []
        for req in security:
            for nm in req:
                sch = schemes.get(nm, {})
                where = f"{sch.get('in', '')} `{sch.get('name', '')}`".strip() if sch.get("name") else sch.get("type", "")
                auth.append(f"{nm} ({where})" if where else nm)
        if auth:
            out += [f"**Auth:** {', '.join(dict.fromkeys(auth))}", ""]

        params = [self.deref(p)[0] for p in (item.get("parameters") or []) + (op.get("parameters") or [])]
        if params:
            out += ["### Parameters", "", "| Name | In | Type | Required | Description |", "|---|---|---|---|---|"]
            for p in params:
                out.append(f"| `{p.get('name')}` | {p.get('in')} | {self.cell(self.type_label(p.get('schema', {})))} | "
                           f"{'yes' if p.get('required') else 'no'} | {self.cell(self.describe(p) or self.describe(p.get('schema', {})))} |")
            out.append("")

        body = self.deref(op.get("requestBody") or {})[0]
        picked = self.pick_content(body.get("content") or {})
        if picked:
            ctype, media = picked
            out += [f"### Request body (`{ctype}`{', required' if body.get('required') else ''})", ""]
            if body.get("description"):
                out += [body["description"].strip(), ""]
            out += self.field_table(media.get("schema", {}))

        responses = op.get("responses") or {}
        if responses:
            out += ["### Responses", ""]
            for code, resp in responses.items():
                resp = self.deref(resp)[0]
                out += [f"#### {code} {resp.get('description', '').strip()}".rstrip(), ""]
                picked = self.pick_content(resp.get("content") or {})
                if picked and picked[1].get("schema"):
                    out += self.field_table(picked[1]["schema"])
        return "\n".join(out).strip() + "\n"

    def match(self, text: str):
        """Find the operation this docs page describes, by its path in the page text."""
        first = re.search(r"\b(GET|POST|PUT|PATCH|DELETE)\b", text)
        page_method = first.group(1) if first else None
        best, best_key = None, None
        for method, path, item, op in self.ops:
            rx = re.sub(r"\\\{.*?\\\}", lambda _: r"[^/\s?\"'`]+", re.escape(path))
            if not re.search(rx + r"(?![\w/{-])", text, re.I):
                continue
            key = (method == page_method, len(path))
            if best_key is None or key > best_key:
                best, best_key = (method, path, item, op), key
        return best


# ---------------------------------------------------------------- main

def frontmatter(meta: dict) -> str:
    return "---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000) + "---\n\n"


def build_index(pages: list[Page], cfg: dict) -> str:
    out = ["# Vervotech documentation index", "",
           f"Mirror of {cfg['base_url']}, same structure as the site. "
           "Read `overview.md` first for the big picture, then open the pages you need.", ""]
    current_sec, current_grp = None, object()
    for p in pages:
        sec = p.section or "Unsorted (new on the site, not yet placed in structure.yaml)"
        if sec != current_sec:
            out += ["", f"## {sec}", ""]
            current_sec, current_grp = sec, object()
            if p.group is None and p.section:
                out += ["### Guides", ""]
        if p.group != current_grp and p.group is not None:
            out += ["", f"### {p.group}", ""]
        current_grp = p.group
        line = f"- [{p.title}]({p.path})"
        if p.meta.get("op"):
            line += f" — `{p.meta['op']}`"
        if p.meta.get("summary"):
            line += f" — {p.meta['summary']}"
        out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


def launch(pw, chrome: str | None):
    path = chrome or os.environ.get("CHROME_PATH")
    return pw.chromium.launch(executable_path=path) if path else pw.chromium.launch()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="sync one page slug and print it (writes nothing)")
    ap.add_argument("--structure", default=str(ROOT / "structure.yaml"))
    ap.add_argument("--out", default=str(ROOT), help="repo root to write into")
    ap.add_argument("--chrome", help="path to a Chrome/Chromium binary (or set CHROME_PATH)")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.structure).read_text(encoding="utf-8"))
    base = cfg["base_url"].rstrip("/")
    out_root = Path(args.out)
    pages = plan_pages(cfg)
    slug_to_path = {p.slug: p.path for p in pages}

    try:
        new = [s for s in sitemap_slugs(base) if is_doc_page(s) and s not in slug_to_path]
    except Exception as e:  # sitemap is only used to detect new pages
        print(f"warning: sitemap not read ({e})", file=sys.stderr)
        new = []
    for s in new:
        pages.append(Page(s, s, f"_unsorted/{s}.md"))
        slug_to_path[s] = f"_unsorted/{s}.md"

    if args.only:
        pages = [p for p in pages if p.slug == args.only] or [Page(args.only, args.only, f"_only/{args.only}.md")]

    specs: dict[str, Spec] = {}
    raw_specs: dict[str, dict] = {}
    for sec in cfg["sections"]:
        if sec.get("openapi"):
            data = http_get(sec["openapi"]).json()
            raw_specs[sec["dir"]] = data
            specs[sec["dir"]] = Spec(data, sec["openapi"])

    results: dict[str, str] = {}
    failures: list[tuple[Page, str]] = []
    with sync_playwright() as pw:
        browser = launch(pw, args.chrome)
        tab = browser.new_context(viewport={"width": 1440, "height": 1000}).new_page()
        for i, p in enumerate(pages, 1):
            url = f"{base}/{p.slug}"
            for attempt in (1, 2):
                try:
                    body = to_markdown(fetch_html(tab, url), p, base, slug_to_path)
                    if len(body) < MIN_PAGE_CHARS:
                        raise ValueError(f"only {len(body)} characters extracted")
                    meta = {"title": p.title, "section": " / ".join(x for x in (p.section, p.group) if x),
                            "source_url": url}
                    spec = specs.get(p.section_dir) if p.slug.endswith("e0") else None
                    hit = spec.match(body) if spec else None
                    if hit:
                        method, path, item, op = hit
                        spec.used.add((method, path))
                        meta["openapi_operation"] = p.meta["op"] = f"{method} {path}"
                        body += "\n\n" + spec.render(*hit)
                    p.meta["summary"] = summary_of(body)
                    results[p.path] = redact(frontmatter(meta) + body + "\n")
                    print(f"[{i}/{len(pages)}] ok   {p.path}" + (f"  ({meta['openapi_operation']})" if hit else ""))
                    break
                except Exception as e:
                    if attempt == 2:
                        failures.append((p, str(e).splitlines()[0]))
                        print(f"[{i}/{len(pages)}] FAIL {p.path}: {failures[-1][1]}", file=sys.stderr)
        browser.close()

    if args.only:
        for text in results.values():
            print("\n" + text)
        return 0 if results else 1

    if len(failures) > MAX_FAILURE_RATE * len(pages):
        print(f"\n{len(failures)}/{len(pages)} pages failed — nothing written.", file=sys.stderr)
        return 1

    tmp = Path(tempfile.mkdtemp(prefix="vervotech-docs-"))
    for rel, text in results.items():
        (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp / rel).write_text(text, encoding="utf-8")
    for p, _ in failures:  # keep the previous version of a page that failed this time
        if (out_root / p.path).exists():
            (tmp / p.path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(out_root / p.path, tmp / p.path)

    for d, data in raw_specs.items():
        (tmp / "openapi").mkdir(exist_ok=True)
        (tmp / "openapi" / f"{d}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        spec = specs[d]
        extra = [o for o in spec.ops if (o[0], o[1]) not in spec.used]
        if extra:
            parts = ["# Operations in the OpenAPI spec without a docs page", "",
                     "> These exist in the published spec but are not in the public docs. They may be internal "
                     "or undocumented: confirm with Vervotech before relying on them.", ""]
            parts += [spec.render(*o, heading=f"## {o[0]} {o[1]}") for o in extra]
            (tmp / d / "spec-only-endpoints.md").parent.mkdir(parents=True, exist_ok=True)
            (tmp / d / "spec-only-endpoints.md").write_text(redact("\n".join(parts)), encoding="utf-8")

    (tmp / "index.md").write_text(redact(build_index(pages, cfg)), encoding="utf-8")

    managed = [s["dir"] for s in cfg["sections"]] + ["_unsorted", "openapi", "index.md"]
    for name in managed:
        dst, src = out_root / name, tmp / name
        if dst.is_dir():
            shutil.rmtree(dst)
        elif dst.exists():
            dst.unlink()
        if src.exists():
            shutil.move(str(src), str(dst))
    shutil.rmtree(tmp, ignore_errors=True)

    big = [f"{f.relative_to(out_root)} ({f.stat().st_size // 1024} KB)" for f in out_root.rglob("*.md")
           if ".git" not in f.parts and f.stat().st_size > 1_000_000]
    if big:
        print("  warning: unusually large files: " + ", ".join(big))
    print(f"\nDone: {len(results)} pages written, {len(failures)} failed (kept previous version).")
    if new:
        print(f"New pages on the site (saved to _unsorted/, add them to structure.yaml): {', '.join(new)}")
    for p, err in failures:
        print(f"  failed: {p.slug} — {err}")
    for d, spec in specs.items():
        unmatched = [p.slug for p in pages if p.section_dir == d and p.slug.endswith("e0") and not p.meta.get("op")]
        if unmatched:
            print(f"  {d}: endpoint pages with no matching OpenAPI operation: {', '.join(unmatched)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())