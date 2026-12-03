# Vervotech documentation index

Mirror of https://docs.vervotech.com, same structure as the site. Read `overview.md` first for the big picture, then open the pages you need.

## Hotel Mapping

### Guides

- [Getting Started](hotel-mapping/guides/getting-started.md) — Vervotech Mappings leverages advanced machine learning algorithms to deliver 99.99% accuracy in uniquely mapping hotel content across multiple sources.
- [Access & Onboarding with Vervotech](hotel-mapping/guides/access-onboarding-with-vervotech.md) — Upon signing up, our Customer Success Team will guide you through the onboarding process. You will receive access to the following essential components for…
- [Explore your providers](hotel-mapping/guides/explore-your-providers.md) — The Vervotech Mappings Portal offers a comprehensive overview of all your configured providers. For each provider, the following details are displayed:
- [Integration and Go Live](hotel-mapping/guides/integration-and-go-live.md) — Once your setup is complete, you can begin downloading hotel content and mappings from all your configured providers through Vervotech's unified web services.
- [Map Providers Content](hotel-mapping/guides/map-providers-content.md) — We usually map and publish provider mappings as well as content within 1 to 48 hours.
- [Webhook](hotel-mapping/guides/webhook.md) — Webhooks are HTTP callbacks triggered by specific events in our system. They provide real-time updates for mappings, enabling seamless communication and…
- [References](hotel-mapping/guides/references.md) — Desired language for the response as a subset of BCP47 format that only uses hyphenated pairs of two-digit language and country codes. Use only ISO639-1…
- [FAQ](hotel-mapping/guides/faq.md) — It is strictly not recommended to make parallel calls for Vervotech Mappings APIs.

### Metadata Content

- [Get Master Hotel Facilities](hotel-mapping/endpoints/metadata-content/get-master-hotel-facilities.md) — `GET /api/3.0/content/GetMasterHotelFacilityGroups` — Returns the complete list of standardized hotel facility groups available for the given account. Use this to map provider-specific facilities to Vervotech…
- [Get Master Hotel Chains](hotel-mapping/endpoints/metadata-content/get-master-hotel-chains.md) — `GET /api/3.0/content/GetMasterHotelChains` — Returns the complete list of master hotel chains available for the given account. Each chain includes associated brand information.
- [Get Master Hotel Brands](hotel-mapping/endpoints/metadata-content/get-master-hotel-brands.md) — `GET /api/3.0/content/GetMasterHotelBrands` — Returns the complete list of master hotel brands available for the given account.
- [Get Master Property Types](hotel-mapping/endpoints/metadata-content/get-master-property-types.md) — `GET /api/3.0/content/GetMasterPropertyTypes` — Returns the complete list of standardized property types (e.g., Hotel, Motel, Resort, Villa) available for the given account.
- [Get All Master Countries](hotel-mapping/endpoints/metadata-content/get-all-master-countries.md) — `GET /api/3.0/content/GetMasterCountryCodes` — Returns all supported countries as key-value pairs, where the key is the ISO country code and the value is the country name.
- [Get All Vervotech IDs](hotel-mapping/endpoints/metadata-content/get-all-vervotech-ids.md) — `GET /api/3.0/hotels/GetAllVervotechIds` — Returns all Vervotech hotel IDs available on your account in a paginated response. Each hotel in the system is assigned a unique Vervotech ID. Use the…

### Mappings

- [Get Mappings](hotel-mapping/endpoints/mappings/get-mappings.md) — `GET /api/3.0/Mappings` — Returns all new and updated hotel mappings on your account since the specified lastUpdateDateTime. This is the recommended API for incremental…
- [Get New Mappings](hotel-mapping/endpoints/mappings/get-new-mappings.md) — `GET /api/3.0/Mappings/GetNewMappings` — Returns mappings that were newly added to your account after the specified lastUpdateDateTime. If a response contains a VervotechId not yet in your system,…
- [Get Updated Mappings](hotel-mapping/endpoints/mappings/get-updated-mappings.md) — `GET /api/3.0/Mappings/GetUpdatedMappings` — Returns mappings whose provider hotel content has been updated on your account since the specified lastUpdateDateTime. Mappings are typically updated when…
- [Get Deleted Mappings](hotel-mapping/endpoints/mappings/get-deleted-mappings.md) — `GET /api/3.0/Mappings/GetDeletedMappings` — Returns mappings that have been deleted from your account since the specified lastUpdateDateTime. It is recommended to fetch deleted mappings regularly to…
- [Get Mapping Statistics](hotel-mapping/endpoints/mappings/get-mapping-statistics.md) — `GET /api/3.0/Mappings/GetMappingStatistics` — Returns aggregate mapping statistics for your account, including counts of unique, duplicate, unmapped, invalid, and total properties. Use this to monitor…
- [Export Mappings File](hotel-mapping/endpoints/mappings/export-mappings-file.md) — `GET /api/3.0/Mappings/ExportMappingsFile` — Exports all mappings for the given account as CSV files and delivers them via email and SFTP. Access the files using the SFTP credentials provided during…
- [Get Mapping Counts](hotel-mapping/endpoints/mappings/get-mapping-counts.md) — `GET /api/3.0/hotels/GetMappingsCount` — Returns the total count of new, updated, or deleted hotel mappings on your account for the specified parameters. Use the apiType parameter to select which…
- [Get Provider Hotel Mappings by Provider ID](hotel-mapping/endpoints/mappings/get-provider-hotel-mappings-by-provider-id.md) — `POST /api/3.0/Mappings/GetProviderHotelMappingsByProviderId` — /mappings/GetProviderHotelMappingsByProviderId
- [Get Provider Hotel Mappings by Vervotech ID](hotel-mapping/endpoints/mappings/get-provider-hotel-mappings-by-vervotech-id.md) — `GET /api/3.0/Mappings/GetProviderHotelMappingsByVervotechId` — /mappings/GetProviderHotelMappingsByVervotechId

### Curated Content

- [Get Updated Curated Content](hotel-mapping/endpoints/curated-content/get-updated-curated-content.md) — `GET /api/3.0/content/GetUpdatedCuratedContent` — Returns curated hotel content for all properties that have been updated since the specified lastUpdateDateTime. Use resumeKey for pagination to retrieve the…
- [Get Curated Content by Provider Hotel IDs](hotel-mapping/endpoints/curated-content/get-curated-content-by-provider-hotel-ids.md) — `POST /api/3.0/content/GetCuratedContentByProvider` — Returns curated hotel content by combining the highest-quality data available across all providers. Submit a list of provider hotel ID and provider family…
- [Get Curated Content by Vervotech IDs](hotel-mapping/endpoints/curated-content/get-curated-content-by-vervotech-ids.md) — `POST /api/3.0/content/GetCuratedContentByVervotechIds` — /content/GetCuratedContentByVervotechIds

### Provider Content

- [Get Unmapped Provider Hotels](hotel-mapping/endpoints/provider-content/get-unmapped-provider-hotels.md) — `POST /api/3.0/content/GetUnmappedProviderHotels` — Returns a paginated list of provider hotels that could not be matched to a Vervotech ID during the mapping process.
- [Get Unmapped Provider Hotels V2](hotel-mapping/endpoints/provider-content/get-unmapped-provider-hotels-v2.md) — `POST /api/3.0/Content/GetUnmappedProviderHotelsV2` — Returns a paginated list of provider hotels that could not be matched to a Vervotech ID during the mapping process. This is an enhanced version with…
- [Create Unmapped Provider Hotels File](hotel-mapping/endpoints/provider-content/create-unmapped-provider-hotels-file.md) — `POST /api/3.0/content/CreateUnmappedProviderHotelsFile` — /content/CreateUnmappedProviderHotelsFile
- [Get All Provider Names](hotel-mapping/endpoints/provider-content/get-all-provider-names.md) — `GET /api/3.0/accountconfig/GetAllProviderNames` — Returns the complete list of master provider names available on the Vervotech platform.
- [Get Provider Content by Provider Hotel IDs](hotel-mapping/endpoints/provider-content/get-provider-content-by-provider-hotel-ids.md) — `POST /api/3.0/content/GetProviderContentByProviderHotelIds` — /content/GetProviderContentByProviderHotelIds
- [Get Provider Content by Vervotech IDs](hotel-mapping/endpoints/provider-content/get-provider-content-by-vervotech-ids.md) — `POST /api/3.0/content/GetProviderContentByVervotechIds` — /content/GetProviderContentByVervotechIds

### Location Content

- [Get Location by ID](hotel-mapping/endpoints/location-content/get-location-by-id.md) — `GET /api/Location/getLocationById` — Returns detailed location information for the specified location ID, including full name, coordinates, city/state/country hierarchy, geographic boundaries,…
- [Get All Locations](hotel-mapping/endpoints/location-content/get-all-locations.md) — `POST /api/Location/getAllLocations` — Returns a paginated list of all locations with details including coordinates, boundaries, and geographic hierarchy. Location data is sourced from OpenStreetMap.

### Operational APIs

- [Review Mappings of Booked Hotels by File](hotel-mapping/endpoints/operational-apis/review-mappings-of-booked-hotels-by-file.md) — `GET /api/3.0/hotels/ReviewMappingsOfBookedHotelsByFile` — /hotels/ReviewMappingsOfBookedHotelsByFile
- [Review Mappings of Booked Hotels](hotel-mapping/endpoints/operational-apis/review-mappings-of-booked-hotels.md) — `POST /api/3.0/hotels/ReviewMappingsOfBookedHotels` — Verifies hotel mappings for booked properties by submitting booking data directly in the request body. If an incorrect mapping is detected, you will be…
- [Start Mapping by SFTP Folder](hotel-mapping/endpoints/operational-apis/start-mapping-by-sftp-folder.md) — `GET /api/3.0/Mappings/StartMappingByFtpFolder` — Triggers the hotel mapping process for provider content files uploaded to the SFTP server. Follow the steps below to prepare, upload, and initiate mapping.
- [Get Mapping History by Run ID](hotel-mapping/endpoints/operational-apis/get-mapping-history-by-run-id.md) — `POST /api/3.0/Mappings/GetMappingHistoryByRunId` — Returns mapping statistics for a specific mapping run, identified by the RunId and provider family name. Use this to track the progress and results of a…

### Dynamic Mapping APIs

- [Find Match](hotel-mapping/endpoints/dynamic-mapping-apis/find-match.md) — `POST /api/3.0/Mappings/FindMatch` — Finds matching hotels across specified providers based on hotel name, address, and coordinates. Submit hotel details in the request body to receive…

### Dual Mapping APIs

- [Overview](hotel-mapping/endpoints/dual-mapping-apis/overview.md) — Dual mapping module is designed to enhance the accuracy and reliability of bookings by re-verifying mappings just before booking confirmations or verifying…
- [Get Mappings by Provider Hotel ID](hotel-mapping/endpoints/dual-mapping-apis/get-mappings-by-provider-hotel-id.md) — /ProviderMappings/GetMappingsByProviderHotelId
- [Get Mappings with Content by Provider Hotel ID](hotel-mapping/endpoints/dual-mapping-apis/get-mappings-with-content-by-provider-hotel-id.md) — /ProviderMappings/GetMappingsWithContentByProviderHotelId
- [Get Dual Mapping API Statistics](hotel-mapping/endpoints/dual-mapping-apis/get-dual-mapping-api-statistics.md) — /ProviderMappings/GetDualMappingAPIStats

## Room Mapping

### Guides

- [Getting Started](room-mapping/guides/getting-started.md) — Travel and hospitality platforms typically aggregate inventory from many Suppliers, Bedbanks, GDSs, OTAs, and direct-connect partners. Each supplier…
- [Choosing Your Integration Path](room-mapping/guides/choosing-your-integration-path.md) — Room mapping is available through three paths. They share the same mapping engine, but they differ in how much you can send at once, how quickly you get an…
- [Preparing Your Request Data](room-mapping/guides/preparing-your-request-data.md) — Mapping quality is bounded by the quality of what you send. The service standardises supplier room names into structured attributes and then groups rooms…
- [Room Name and Description Guidelines](room-mapping/guides/room-name-and-description-guidelines.md) — This page is written for accommodation suppliers. Pass it on to the suppliers whose content you send to Vervotech, or apply it directly where you control…
- [Integration Guidelines and Go Live](room-mapping/guides/integration-guidelines-and-go-live.md) — A practical sequence for integrating room mapping, and a checklist to run before you go live.
- [Room Mapping Customizations](room-mapping/guides/room-mapping-customizations.md) — This document describes how the Room Mapping engine decides that two supplier rooms are equivalent, the rule types that govern grouping behavior, the…
- [Service Limits](room-mapping/guides/service-limits.md) — The limits below are the service limits and operational characteristics of the room mapping service. They describe what the service accepts and how it behaves.
- [Preparing Your Files](room-mapping/guides/preparing-your-files.md) — Offline room mapping via file upload. Provide room information from your suppliers in CSV format and receive standardized room mappings in return.
- [How Supplier Content Is Standardised](room-mapping/guides/how-supplier-content-is-standardised.md) — Every room you send passes through the same standardisation pipeline before any grouping happens. Knowing what that pipeline does, and what it keys off,…
- [FAQ](room-mapping/guides/faq.md) — This FAQ consolidates the questions Vervotech customers most frequently ask about Room Mapping, grouped by audience.
- [References](room-mapping/guides/references.md) — Desired language for the response as a subset of BCP47 format that only uses hyphenated pairs of two-digit language and country codes. Use only ISO639-1…

### Mapping API

- [Map Rooms](room-mapping/endpoints/mapping-api/map-rooms.md) — GET](get-master-room-amenities.md "Get Master Room Amenities")
- [Get Master Room Amenities](room-mapping/endpoints/mapping-api/get-master-room-amenities.md) — GET](get-master-room-amenities.md "Get Master Room Amenities")
- [Get Master Room Attributes](room-mapping/endpoints/mapping-api/get-master-room-attributes.md) — GET](get-master-room-amenities.md "Get Master Room Amenities")
- [Get Provider Names](room-mapping/endpoints/mapping-api/get-provider-names.md) — GET](get-master-room-amenities.md "Get Master Room Amenities")
- [Get All Provider Names](room-mapping/endpoints/mapping-api/get-all-provider-names.md) — GET](get-master-room-amenities.md "Get Master Room Amenities")

### Async Room Mapping API

- [Get Async Room Mapping Response](room-mapping/endpoints/async-room-mapping-api/get-async-room-mapping-response.md) — POST](get-async-room-mapping-response.md "Get Async Room Mapping Response")
- [Map Large Rooms Async](room-mapping/endpoints/async-room-mapping-api/map-large-rooms-async.md) — POST](get-async-room-mapping-response.md "Get Async Room Mapping Response")

### Board Basis Mappings

- [Get All Master Board Basis](room-mapping/endpoints/board-basis-mappings/get-all-master-board-basis.md) — GET](get-all-master-board-basis.md "Get All Master Board Basis")
- [Map Board Basis](room-mapping/endpoints/board-basis-mappings/map-board-basis.md) — GET](get-all-master-board-basis.md "Get All Master Board Basis")

### File Based Room Mapping (Offline)

- [Download Mapped File Or Sample File](room-mapping/endpoints/file-based-room-mapping-offline/download-mapped-file-or-sample-file.md) — GET](download-mapped-file-or-sample-file.md "Download Mapped File Or Sample File")
- [Submit Rooms File](room-mapping/endpoints/file-based-room-mapping-offline/submit-rooms-file.md) — GET](download-mapped-file-or-sample-file.md "Download Mapped File Or Sample File")
- [Get File Mapping Status](room-mapping/endpoints/file-based-room-mapping-offline/get-file-mapping-status.md) — GET](download-mapped-file-or-sample-file.md "Download Mapped File Or Sample File")
