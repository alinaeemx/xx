# Operations in the OpenAPI spec without a docs page

> These exist in the published spec but are not in the public docs. They may be internal or undocumented: confirm with Vervotech before relying on them.

## GET /api/aiverdict/health

`GET https://hotelmapping.vervotech.com/api/aiverdict/health`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## GET /api/aiverdict/runs

`GET https://hotelmapping.vervotech.com/api/aiverdict/runs`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## POST /api/aiverdict/runs

`POST https://hotelmapping.vervotech.com/api/aiverdict/runs`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string, nullable | no |  |
| `accountId` | string, nullable | no |  |
| `name` | string, nullable | no |  |
| `kind` | string, nullable | no |  |
| `status` | string, nullable | no |  |
| `priority` | integer (int32) | no |  |
| `filter` | Unica.Core.Contracts.Models.AIServiceModels.UnmappedSearchRequest (object) | no |  |
| `filter.providerFamily` | string, nullable | no |  |
| `filter.providerFamilies` | array of string, nullable | no |  |
| `filter.countryCode` | string, nullable | no |  |
| `filter.city` | string, nullable | no |  |
| `filter.name` | string, nullable | no |  |
| `filter.masterPropertyTypes` | array of string, nullable | no |  |
| `filter.starMin` | integer (int32), nullable | no |  |
| `filter.starMax` | integer (int32), nullable | no |  |
| `filter.requireGeocode` | boolean | no |  |
| `filter.skip` | integer (int32) | no |  |
| `filter.searchAfter` | array of string, nullable | no |  |
| `filter.limit` | integer (int32) | no |  |
| `filter.sample` | integer (int32) | no |  |
| `threshold` | number (double) | no |  |
| `applyGuards` | boolean | no |  |
| `limit` | integer (int32) | no |  |
| `total` | integer (int64) | no |  |
| `processed` | integer (int32) | no |  |
| `skip` | integer (int32) | no |  |
| `cursor` | array of string, nullable | no |  |
| `approved` | integer (int32) | no |  |
| `rejected` | integer (int32) | no |  |
| `abstained` | integer (int32) | no |  |
| `droppedByGuards` | integer (int32) | no |  |
| `noCandidate` | integer (int32) | no |  |
| `reusedFromCache` | integer (int32) | no |  |
| `model` | string, nullable | no |  |
| `modelVersion` | string, nullable | no |  |
| `error` | string, nullable | no |  |
| `createdOn` | string (date-time) | no |  |
| `updatedOn` | string (date-time) | no |  |

### Responses

#### 200 OK

## GET /api/aiverdict/verdicts

`GET https://hotelmapping.vervotech.com/api/aiverdict/verdicts`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `runId` | query | string | no |  |
| `limit` | query | integer (int32) | no | Default: `200` |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## POST /api/aiverdict/unmapped

`POST https://hotelmapping.vervotech.com/api/aiverdict/unmapped`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `providerFamily` | string, nullable | no |  |
| `providerFamilies` | array of string, nullable | no |  |
| `countryCode` | string, nullable | no |  |
| `city` | string, nullable | no |  |
| `name` | string, nullable | no |  |
| `masterPropertyTypes` | array of string, nullable | no |  |
| `starMin` | integer (int32), nullable | no |  |
| `starMax` | integer (int32), nullable | no |  |
| `requireGeocode` | boolean | no |  |
| `skip` | integer (int32) | no |  |
| `searchAfter` | array of string, nullable | no |  |
| `limit` | integer (int32) | no |  |
| `sample` | integer (int32) | no |  |

### Responses

#### 200 OK

## POST /api/aiverdict/score

`POST https://hotelmapping.vervotech.com/api/aiverdict/score`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `filter` | Unica.Core.Contracts.Models.AIServiceModels.UnmappedSearchRequest (object) | no |  |
| `filter.providerFamily` | string, nullable | no |  |
| `filter.providerFamilies` | array of string, nullable | no |  |
| `filter.countryCode` | string, nullable | no |  |
| `filter.city` | string, nullable | no |  |
| `filter.name` | string, nullable | no |  |
| `filter.masterPropertyTypes` | array of string, nullable | no |  |
| `filter.starMin` | integer (int32), nullable | no |  |
| `filter.starMax` | integer (int32), nullable | no |  |
| `filter.requireGeocode` | boolean | no |  |
| `filter.skip` | integer (int32) | no |  |
| `filter.searchAfter` | array of string, nullable | no |  |
| `filter.limit` | integer (int32) | no |  |
| `filter.sample` | integer (int32) | no |  |
| `threshold` | number (double) | no |  |
| `applyGuards` | boolean | no |  |
| `take` | integer (int32) | no |  |
| `runId` | string, nullable | no |  |
| `cacheDays` | integer (int32) | no |  |

### Responses

#### 200 OK

## POST /api/Automation/execute-ftp-creation

`POST https://hotelmapping.vervotech.com/api/Automation/execute-ftp-creation`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `targetProject` | string, nullable | no |  |
| `targetRepoId` | string, nullable | no |  |
| `targetFilePath` | string, nullable | no |  |
| `targetBranch` | string, nullable | no |  |
| `userEmail` | string, nullable | no |  |
| `ftpCount` | integer (int32) | no |  |

### Responses

#### 200 OK

## POST /api/Automation/generate-files

`POST https://hotelmapping.vervotech.com/api/Automation/generate-files`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `startSftpNum` | query | integer (int32) | no |  |
| `startServerNum` | query | integer (int32) | no |  |
| `totalSftp` | query | integer (int32) | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## GET /api/3.0/Billing/GetBillingHistory

`GET https://hotelmapping.vervotech.com/api/3.0/Billing/GetBillingHistory`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `limit` | query | integer (int32) | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `billingEntries` | array of Unica.Core.Contracts.Models.Billing.BillingEntry (object), nullable | no |  |
| `billingEntries[].accountId` | string, nullable | no |  |
| `billingEntries[].clientLegalName` | string, nullable | no |  |
| `billingEntries[].rechargeAmount` | number (double) | no |  |
| `billingEntries[].transactionId` | string, nullable | no |  |
| `billingEntries[].addOn` | string, nullable | no |  |
| `billingEntries[].userName` | string, nullable | no |  |
| `billingEntries[].rechargeType` | string, nullable | no |  |
| `billingEntries[].apiCalls` | integer (int32) | no |  |
| `billingEntries[].bonusCall` | integer (int32) | no |  |
| `billingEntries[].createdOn` | string (date-time) | no |  |
| `billingEntries[].paymentDate` | string (date-time), nullable | no |  |
| `billingEntries[].comment` | string, nullable | no |  |

## POST /api/3.0/Billing/Credit

`POST https://hotelmapping.vervotech.com/api/3.0/Billing/Credit`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `accountId` | string, nullable | no |  |
| `clientLegalName` | string, nullable | no |  |
| `rechargeAmount` | number (double) | no |  |
| `transactionId` | string, nullable | no |  |
| `addOn` | string, nullable | no |  |
| `userName` | string, nullable | no |  |
| `rechargeType` | string, nullable | no |  |
| `apiCalls` | integer (int32) | no |  |
| `bonusCall` | integer (int32) | no |  |
| `createdOn` | string (date-time) | no |  |
| `paymentDate` | string (date-time), nullable | no |  |
| `comment` | string, nullable | no |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |

## POST /api/3.0/Billing/Debit

`POST https://hotelmapping.vervotech.com/api/3.0/Billing/Debit`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |

## GET /api/3.0/Billing/GetLatestBillingRecordsForAllAccounts

`GET https://hotelmapping.vervotech.com/api/3.0/Billing/GetLatestBillingRecordsForAllAccounts`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `billingEntries` | array of Unica.Core.Contracts.Models.Billing.BillingEntry (object), nullable | no |  |
| `billingEntries[].accountId` | string, nullable | no |  |
| `billingEntries[].clientLegalName` | string, nullable | no |  |
| `billingEntries[].rechargeAmount` | number (double) | no |  |
| `billingEntries[].transactionId` | string, nullable | no |  |
| `billingEntries[].addOn` | string, nullable | no |  |
| `billingEntries[].userName` | string, nullable | no |  |
| `billingEntries[].rechargeType` | string, nullable | no |  |
| `billingEntries[].apiCalls` | integer (int32) | no |  |
| `billingEntries[].bonusCall` | integer (int32) | no |  |
| `billingEntries[].createdOn` | string (date-time) | no |  |
| `billingEntries[].paymentDate` | string (date-time), nullable | no |  |
| `billingEntries[].comment` | string, nullable | no |  |

## GET /api/3.0/Billing/GetCurrentAPIBalance

`GET https://hotelmapping.vervotech.com/api/3.0/Billing/GetCurrentAPIBalance`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `usageBalances` | array of Unica.Core.Contracts.Models.Billing.UsageBalanceDetails (object), nullable | no |  |
| `usageBalances[].id` | string, nullable | no |  |
| `usageBalances[].accountId` | string, nullable | no |  |
| `usageBalances[].addOn` | string, nullable | no |  |
| `usageBalances[].currentApiBalance` | integer (int32) | no |  |
| `usageBalances[].nextAlertCount` | integer (int32) | no |  |

## GET /api/ClientSelfService/access

`GET https://hotelmapping.vervotech.com/api/ClientSelfService/access`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## GET /api/ClientSelfService/users

`GET https://hotelmapping.vervotech.com/api/ClientSelfService/users`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## POST /api/ClientSelfService/users

`POST https://hotelmapping.vervotech.com/api/ClientSelfService/users`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string, nullable | no |  |
| `email` | string, nullable | no |  |
| `role` | string, nullable | no |  |

### Responses

#### 200 OK

## POST /api/ClientSelfService/users/block

`POST https://hotelmapping.vervotech.com/api/ClientSelfService/users/block`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `userId` | string, nullable | no |  |
| `blocked` | boolean | no |  |

### Responses

#### 200 OK

## POST /api/ClientSelfService/users/reset

`POST https://hotelmapping.vervotech.com/api/ClientSelfService/users/reset`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `userId` | string, nullable | no |  |
| `blocked` | boolean | no |  |

### Responses

#### 200 OK

## POST /api/ContentFiles/supplier/startmapping

`POST https://hotelmapping.vervotech.com/api/ContentFiles/supplier/startmapping`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `clientId` | query | string | no |  |
| `filePath` | query | string | no |  |
| `keepCurrentFileMapping` | query | boolean | no | Default: `False` |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `uploadHistory` | array of Unica.Core.Contracts.Models.UploadHistory (object), nullable | no |  |
| `uploadHistory[].runId` | string, nullable | no |  |
| `uploadHistory[].language` | string, nullable | no |  |
| `uploadHistory[].clientCode` | string, nullable | no |  |
| `uploadHistory[].originalFileName` | string, nullable | no |  |
| `uploadHistory[].fileType` | string, nullable | no |  |
| `uploadHistory[].fileUploadUrl` | string, nullable | no |  |
| `uploadHistory[].resultDownloadUrl` | string, nullable | no |  |
| `uploadHistory[].estimatedCompletionTime` | string, nullable | no |  |
| `uploadHistory[].workFlowType` | string, nullable | no |  |
| `uploadHistory[].downloadedHotelsCount` | integer (int32) | no |  |
| `uploadHistory[].recycleDisabledCount` | integer (int32) | no |  |
| `uploadHistory[].recycleCircuitTrippedOn` | string (date-time), nullable | no |  |
| `uploadHistory[].preSuspectCount` | any, nullable | no |  |
| `uploadHistory[].startDate` | string (date-time) | no |  |
| `uploadHistory[].endDate` | string (date-time) | no |  |
| `uploadHistory[].lastUpdatedDateTime` | string (date-time) | no |  |
| `uploadHistory[].contentDownloadFinishedOn` | string (date-time) | no |  |
| `uploadHistory[].missingChainCodes` | integer (int32) | no |  |
| `uploadHistory[].missingChainNames` | integer (int32) | no |  |
| `uploadHistory[].missingPropertyType` | integer (int32) | no |  |
| `uploadHistory[].missingLat` | integer (int32) | no |  |
| `uploadHistory[].missingLong` | integer (int32) | no |  |
| `uploadHistory[].status` | Unica.Core.Contracts.Models.DownloadStatsStatus (string) | no | Allowed: `None`, `InProcess`, `Aborted`, `ContentDownloadFinished`, `Completed`, `Failed` |
| `uploadHistory[].isHotelDisablerCompleted` | boolean | no |  |
| `uploadHistory[].hotelDisablerStatus` | string, nullable | no |  |
| `uploadHistory[].facilityMatchedCount` | integer (int32) | no |  |
| `uploadHistory[].matcherProcessedCount` | integer (int32) | no |  |
| `uploadHistory[].key` | string, nullable | no |  |
| `uploadHistory[].isExclusiveDownloader` | boolean | no |  |
| `uploadHistory[].downloadStats` | array of Unica.Core.Contracts.Models.DownloadStats (object), nullable | no |  |
| `uploadHistory[].downloadStats[].runId` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].language` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].clientCode` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].originalFileName` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].fileType` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].fileUploadUrl` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].resultDownloadUrl` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].estimatedCompletionTime` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].workFlowType` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].totalProviderCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].disabledCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].recycledCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].newCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].downloadedHotelsCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].newlyMappedCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].matchCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].updateCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].suspectCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].recycleSuspectCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].recycleMappedCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].recycleDisabledCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].recycleCircuitTrippedOn` | string (date-time), nullable | no |  |
| `uploadHistory[].downloadStats[].preSuspectCount` | any, nullable | no |  |
| `uploadHistory[].downloadStats[].publishCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].startDate` | string (date-time) | no |  |
| `uploadHistory[].downloadStats[].endDate` | string (date-time) | no |  |
| `uploadHistory[].downloadStats[].lastUpdatedDateTime` | string (date-time) | no |  |
| `uploadHistory[].downloadStats[].contentDownloadFinishedOn` | string (date-time) | no |  |
| `uploadHistory[].downloadStats[].propertiesCreditsUsed` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingAddress` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingZipCodes` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingPhones` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingGeoCodes` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingCountryCodes` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingHotelChains` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingChainCodes` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingChainNames` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingStarRatings` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingCity` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingFax` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingName` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingState` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingPropertyType` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingLat` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].missingLong` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].uniqueProperties` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].status` | Unica.Core.Contracts.Models.DownloadStatsStatus (string) | no | Allowed: `None`, `InProcess`, `Aborted`, `ContentDownloadFinished`, `Completed`, `Failed` Fields: same as `Unica.Core.Contracts.Models.DownloadStatsStatus` above. |
| `uploadHistory[].downloadStats[].isHotelDisablerCompleted` | boolean | no |  |
| `uploadHistory[].downloadStats[].hotelDisablerStatus` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].invalidHotels` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].testProperties` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].inValidHotelNamesFormat` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].inValidAddressFormat` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].facilityMatchedCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].matcherProcessedCount` | integer (int32) | no |  |
| `uploadHistory[].downloadStats[].key` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].providerFamily` | string, nullable | no |  |
| `uploadHistory[].downloadStats[].isExclusiveDownloader` | boolean | no |  |
| `uploadHistory[].downloadStats[].isScheduledDownloader` | boolean | no |  |
| `uploadHistory[].downloadStats[].isSpecificSync` | boolean | no |  |
| `uploadHistory[].disabledCount` | integer (int32) | no |  |
| `uploadHistory[].missingCountryCodes` | integer (int32) | no |  |
| `uploadHistory[].missingGeoCodes` | integer (int32) | no |  |
| `uploadHistory[].missingHotelChains` | integer (int32) | no |  |
| `uploadHistory[].missingPhones` | integer (int32) | no |  |
| `uploadHistory[].missingStarRatings` | integer (int32) | no |  |
| `uploadHistory[].missingZipCodes` | integer (int32) | no |  |
| `uploadHistory[].missingCity` | integer (int32) | no |  |
| `uploadHistory[].missingFax` | integer (int32) | no |  |
| `uploadHistory[].missingName` | integer (int32) | no |  |
| `uploadHistory[].missingState` | integer (int32) | no |  |
| `uploadHistory[].missingAddress` | integer (int32) | no |  |
| `uploadHistory[].matchCount` | integer (int32) | no |  |
| `uploadHistory[].newCount` | integer (int32) | no |  |
| `uploadHistory[].newlyMappedCount` | integer (int32) | no |  |
| `uploadHistory[].propertiesCreditsUsed` | integer (int32) | no |  |
| `uploadHistory[].publishCount` | integer (int32) | no |  |
| `uploadHistory[].recycledCount` | integer (int32) | no |  |
| `uploadHistory[].recycleMappedCount` | integer (int32) | no |  |
| `uploadHistory[].recycleSuspectCount` | integer (int32) | no |  |
| `uploadHistory[].suspectCount` | integer (int32) | no |  |
| `uploadHistory[].totalProviderCount` | integer (int32) | no |  |
| `uploadHistory[].uniqueProperties` | integer (int32) | no |  |
| `uploadHistory[].updateCount` | integer (int32) | no |  |
| `uploadHistory[].invalidHotels` | integer (int32) | no |  |
| `uploadHistory[].testProperties` | integer (int32) | no |  |
| `uploadHistory[].inValidHotelNamesFormat` | integer (int32) | no |  |
| `uploadHistory[].inValidAddressFormat` | integer (int32) | no |  |
| `uploadHistory[].storageFilePath` | string, nullable | no |  |
| `uploadHistory[].mappedHotelsFile` | string, nullable | no |  |
| `uploadHistory[].newHotelsFile` | string, nullable | no |  |
| `uploadHistory[].processedHotelsFile` | string, nullable | no |  |
| `uploadHistory[].suspectHotelsFile` | string, nullable | no |  |
| `uploadHistory[].masterHotelsFile` | string, nullable | no |  |
| `uploadHistory[].revisedFileName` | string, nullable | no |  |
| `uploadHistory[].providersToImport` | string, nullable | no |  |
| `uploadHistory[].contentImportUrl` | string, nullable | no |  |
| `uploadHistory[].validationMessage` | string, nullable | no |  |
| `uploadHistory[].providerFamily` | string, nullable | no |  |
| `uploadHistory[].providerKey` | string, nullable | no |  |
| `uploadHistory[].isScheduledDownloader` | boolean | no |  |
| `uploadHistory[].shouldRemoveInactiveProperties` | boolean | no |  |
| `uploadHistory[].accountSpecificSupplierFile` | string, nullable | no |  |
| `uploadHistory[].syncedChannelIds` | array of string, nullable | no |  |
| `uploadHistory[].lastWebhookStatus` | string, nullable | no |  |
| `uploadHistory[].lastWebhookAttemptOn` | string (date-time), nullable | no |  |
| `uploadHistory[].channelCounts` | map of integer (int32), nullable | no |  |
| `uploadHistory[].isFullSync` | boolean, nullable | no |  |
| `uploadHistory[].suspectMismatchResult` | string, nullable | no |  |

## GET /api/File/list

`GET https://hotelmapping.vervotech.com/api/File/list`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `path` | query | string | no | Default: `` |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## POST /api/File/create

`POST https://hotelmapping.vervotech.com/api/File/create`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `path` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## POST /api/File/upload

`POST https://hotelmapping.vervotech.com/api/File/upload`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`multipart/form-data`)

| Field | Type | Required | Description |
|---|---|---|---|
| `accountId` | string | no |  |
| `path` | string | no |  |
| `file` | string (binary) | no |  |

### Responses

#### 200 OK

## GET /api/File/download

`GET https://hotelmapping.vervotech.com/api/File/download`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `filePath` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

## GET /api/File/file-headers

`GET https://hotelmapping.vervotech.com/api/File/file-headers`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `filePath` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `headers` | map of string, nullable, nullable | no |  |

## POST /api/File/update-headers

`POST https://hotelmapping.vervotech.com/api/File/update-headers`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `accountId` | query | string | no |  |
| `filePath` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

Type: `map of string`

### Responses

#### 200 OK

## POST /api/3.0/hotels/GetActiveUnicaIds

`POST https://hotelmapping.vervotech.com/api/3.0/hotels/GetActiveUnicaIds`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `unicaIds` | array of integer (int32), nullable | no |  |

### Responses

#### 200 OK

## GET /api/3.0/Mappings/GetContentUpdatedMappings

`GET https://hotelmapping.vervotech.com/api/3.0/Mappings/GetContentUpdatedMappings`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `resumeKey` | query | string | no |  |
| `limit` | query | integer (int32) | no |  |
| `lastUpdateDateTime` | query | string | no |  |
| `providerFamily` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `resumeKey` | string, nullable | no |  |
| `mappings` | array of Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingRes (object), nullable | no |  |
| `mappings[].vervotechId` | integer (int32) | no |  |
| `mappings[].providerHotelId` | string, nullable | no |  |
| `mappings[].providerName` | string, nullable | no |  |
| `mappings[].channelIds` | array of string, nullable | no |  |
| `mappings[].providerLocationCode` | string, nullable | no |  |
| `mappings[].type` | Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingType (string) | no | Allowed: `New`, `Update`, `Delete` |

## GET /api/3.0/Mappings/GetProviderHotelMappingHistory

`GET https://hotelmapping.vervotech.com/api/3.0/Mappings/GetProviderHotelMappingHistory`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `providerFamily` | query | string | no |  |
| `providerHotelId` | query | string | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `providerHotelHistory` | array of Unica.Core.Contracts.Models.ProviderHotelHistory (object), nullable | no |  |
| `providerHotelHistory[].vervotechId` | integer (int32) | no |  |
| `providerHotelHistory[].createdOn` | string (date-time) | no |  |
| `providerHotelHistory[].lastUpdated` | string (date-time) | no |  |
| `providerHotelHistory[].modifiedOn` | string (date-time) | no |  |
| `providerHotelHistory[].disabledOn` | string (date-time) | no |  |
| `providerHotelHistory[].isDisabled` | boolean | no |  |
| `providerHotelHistory[].runId` | string, nullable | no |  |
| `providerHotelHistory[].providerHotelId` | string, nullable | no |  |
| `providerHotelHistory[].providerFamily` | string, nullable | no |  |
| `providerHotelHistory[].channelIds` | string, nullable | no |  |
| `activeChannels` | string, nullable | no |  |

## POST /api/3.0/Mappings/PushMapping

`POST https://hotelmapping.vervotech.com/api/3.0/Mappings/PushMapping`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `vervotechId` | integer (int32) | no |  |
| `providerHotelId` | string, nullable | no |  |
| `providerName` | string, nullable | no |  |
| `channelIds` | array of string, nullable | no |  |
| `modifiedOn` | string (date-time) | no |  |
| `providerLocationCode` | string, nullable | no |  |
| `type` | Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingType (string) | no | Allowed: `New`, `Update`, `Delete` |

### Responses

#### 200 OK

## GET /api/3.0/content/GetProviderHotelIdsByVervotechId

`GET https://hotelmapping.vervotech.com/api/3.0/content/GetProviderHotelIdsByVervotechId`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `vervotechId` | query | integer (int32) | no |  |
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `vervotechId` | integer (int32) | no |  |
| `count` | integer (int32) | no |  |
| `providerHotels` | array of Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.HotelProviderIdentifierV3 (object), nullable | no |  |
| `providerHotels[].providerHotelId` | string, nullable | no |  |
| `providerHotels[].providerFamily` | string, nullable | no |  |
| `providerHotels[].channelIds` | array of string, nullable | no |  |

## GET /api/3.0/content/GetMasterTagsList

`GET https://hotelmapping.vervotech.com/api/3.0/content/GetMasterTagsList`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `masterTags` | array of Unica.Core.Contracts.Models.MasterTags.Tags (object), nullable | no |  |
| `masterTags[].id` | integer (int32) | no |  |
| `masterTags[].name` | string, nullable | no |  |

## POST /api/3.0/content/GetProviderMappedAndUnmapped

`POST https://hotelmapping.vervotech.com/api/3.0/content/GetProviderMappedAndUnmapped`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `providerFamily` | string, nullable | no |  |
| `providerHotelIds` | array of string, nullable | no |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `hotels` | array of Unica.Core.Contracts.Models.ProviderHotel (object), nullable | no |  |
| `hotels[].unicaId` | integer (int32) | no |  |
| `hotels[].name` | string, nullable | no |  |
| `hotels[].providerFamily` | string, nullable | no |  |
| `hotels[].geoCode` | Unica.Core.Contracts.Models.GeoCode (object) | no |  |
| `hotels[].geoCode.lat` | number (float) | no |  |
| `hotels[].geoCode.long` | number (float) | no |  |
| `hotels[].geoPoint` | MongoDB.Driver.GeoJsonObjectModel.GeoJsonPoint_1_MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates_ (object) | no |  |
| `hotels[].geoPoint.boundingBox` | MongoDB.Driver.GeoJsonObjectModel.GeoJsonBoundingBox_1_MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates_ (object) | no |  |
| `hotels[].geoPoint.boundingBox.max` | MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates (object) | no |  |
| `hotels[].geoPoint.boundingBox.max.values` | array of number (double), nullable | no |  |
| `hotels[].geoPoint.boundingBox.max.longitude` | number (double) | no |  |
| `hotels[].geoPoint.boundingBox.max.latitude` | number (double) | no |  |
| `hotels[].geoPoint.boundingBox.min` | MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates (object) | no | Fields: same as `MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates` above. |
| `hotels[].geoPoint.coordinateReferenceSystem` | MongoDB.Driver.GeoJsonObjectModel.GeoJsonCoordinateReferenceSystem (object) | no |  |
| `hotels[].geoPoint.coordinateReferenceSystem.type` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers` | array of MongoDB.Bson.BsonElement (object), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].name` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value` | MongoDB.Bson.BsonValue (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonNull` | MongoDB.Bson.BsonNull (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.code` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonJavaScriptWithScope.scope` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonNull` | MongoDB.Bson.BsonNull (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMaxKey.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonNull` | MongoDB.Bson.BsonNull (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonMinKey.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull` | MongoDB.Bson.BsonNull (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonNull.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.pattern` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonRegularExpression.options` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonSymbol.name` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no | Fields: same as `MongoDB.Bson.BsonTimestamp` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.value` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.increment` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonTimestamp.timestamp` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonArray` | array of MongoDB.Bson.BsonValue (object), nullable | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonBinaryData` | MongoDB.Bson.BsonBinaryData (object) | no | Fields: same as `MongoDB.Bson.BsonBinaryData` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no | Fields: same as `MongoDB.Bson.BsonTimestamp` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no | Fields: same as `MongoDB.Bson.BsonUndefined` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonUndefined.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableObjectId.timestamp` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableObjectId.creationTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asRegex` | System.Text.RegularExpressions.Regex (object) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asRegex.options` | System.Text.RegularExpressions.RegexOptions (string) | no | Allowed: `None`, `IgnoreCase`, `Multiline`, `ExplicitCapture`, `Compiled`, `Singleline`, `IgnorePatternWhitespace`, `RightToLeft`, `ECMAScript`, `CultureInvariant`, `NonBacktracking` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asRegex.rightToLeft` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asRegex.matchTimeout` | string (date-span) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScript.code` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no | Fields: same as `MongoDB.Bson.BsonTimestamp` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no | Fields: same as `MongoDB.Bson.BsonUndefined` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asRegex` | System.Text.RegularExpressions.Regex (object) | no | Fields: same as `System.Text.RegularExpressions.Regex` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` Fields: same as `MongoDB.Bson.BsonType` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDateTime.millisecondsSinceEpoch` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no | Fields: same as `MongoDB.Bson.BsonTimestamp` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no | Fields: same as `MongoDB.Bson.BsonUndefined` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asRegex` | System.Text.RegularExpressions.Regex (object) | no | Fields: same as `System.Text.RegularExpressions.Regex` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` Fields: same as `MongoDB.Bson.BsonType` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.bytes` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asBsonBinaryData.subType` | MongoDB.Bson.BsonBinarySubType (string) | no | Allowed: `Binary`, `Function`, `OldBinary`, `UuidLegacy`, `UuidStandard`, `MD5`, `Encrypted`, `Column`, `Sensitive`, `Vector`, `UserDefined` |
| `hotels[].geoPoint.extraMembers[].value.asBsonDateTime` | MongoDB.Bson.BsonDateTime (object) | no | Fields: same as `MongoDB.Bson.BsonDateTime` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonDocument` | array of MongoDB.Bson.BsonElement (object), nullable | no | Fields: same as `MongoDB.Bson.BsonElement` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonJavaScript` | MongoDB.Bson.BsonJavaScript (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScript` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonJavaScriptWithScope` | MongoDB.Bson.BsonJavaScriptWithScope (object) | no | Fields: same as `MongoDB.Bson.BsonJavaScriptWithScope` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonMaxKey` | MongoDB.Bson.BsonMaxKey (object) | no | Fields: same as `MongoDB.Bson.BsonMaxKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonMinKey` | MongoDB.Bson.BsonMinKey (object) | no | Fields: same as `MongoDB.Bson.BsonMinKey` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonNull` | MongoDB.Bson.BsonNull (object) | no | Fields: same as `MongoDB.Bson.BsonNull` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonRegularExpression` | MongoDB.Bson.BsonRegularExpression (object) | no | Fields: same as `MongoDB.Bson.BsonRegularExpression` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonSymbol` | MongoDB.Bson.BsonSymbol (object) | no | Fields: same as `MongoDB.Bson.BsonSymbol` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonTimestamp` | MongoDB.Bson.BsonTimestamp (object) | no | Fields: same as `MongoDB.Bson.BsonTimestamp` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonUndefined` | MongoDB.Bson.BsonUndefined (object) | no | Fields: same as `MongoDB.Bson.BsonUndefined` above. |
| `hotels[].geoPoint.extraMembers[].value.asBsonValue` | MongoDB.Bson.BsonValue (object) | no | Fields: same as `MongoDB.Bson.BsonValue` above. |
| `hotels[].geoPoint.extraMembers[].value.asByteArray` | string (byte), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asDecimal` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asDouble` | number (double) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asGuid` | string (uuid) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asInt32` | integer (int32) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asInt64` | integer (int64) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asLocalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableBoolean` | boolean, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableDecimal` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableDecimal128` | MongoDB.Bson.Decimal128 (object) | no | Fields: same as `MongoDB.Bson.Decimal128` above. |
| `hotels[].geoPoint.extraMembers[].value.asNullableDouble` | number (double), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableGuid` | string (uuid), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableInt32` | integer (int32), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableInt64` | integer (int64), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableLocalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asNullableObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asNullableUniversalTime` | string (date-time), nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asObjectId` | MongoDB.Bson.ObjectId (object) | no | Fields: same as `MongoDB.Bson.ObjectId` above. |
| `hotels[].geoPoint.extraMembers[].value.asRegex` | System.Text.RegularExpressions.Regex (object) | no | Fields: same as `System.Text.RegularExpressions.Regex` above. |
| `hotels[].geoPoint.extraMembers[].value.asString` | string, nullable | no |  |
| `hotels[].geoPoint.extraMembers[].value.asUniversalTime` | string (date-time) | no |  |
| `hotels[].geoPoint.extraMembers[].value.bsonType` | MongoDB.Bson.BsonType (string) | no | Allowed: `EndOfDocument`, `Double`, `String`, `Document`, `Array`, `Binary`, `Undefined`, `ObjectId`, `Boolean`, `DateTime`, `Null`, `RegularExpression`, `JavaScript`, `Symbol`, `JavaScriptWithScope`, `Int32`, `Timestamp`, `Int64`, `Decimal128`, `MaxKey`, `MinKey` Fields: same as `MongoDB.Bson.BsonType` above. |
| `hotels[].geoPoint.extraMembers[].value.isBoolean` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonArray` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonBinaryData` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonDateTime` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonDocument` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonJavaScript` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonJavaScriptWithScope` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonMaxKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonMinKey` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonNull` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonRegularExpression` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonSymbol` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonTimestamp` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isBsonUndefined` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isDecimal128` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isDouble` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isGuid` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isInt32` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isInt64` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isNumeric` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isObjectId` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isString` | boolean | no |  |
| `hotels[].geoPoint.extraMembers[].value.isValidDateTime` | boolean | no |  |
| `hotels[].geoPoint.coordinates` | MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates (object) | no | Fields: same as `MongoDB.Driver.GeoJsonObjectModel.GeoJson2DGeographicCoordinates` above. |
| `hotels[].geoPoint.type` | MongoDB.Driver.GeoJsonObjectModel.GeoJsonObjectType (string) | no | Allowed: `Feature`, `FeatureCollection`, `GeometryCollection`, `LineString`, `MultiLineString`, `MultiPoint`, `MultiPolygon`, `Point`, `Polygon` |
| `hotels[].providerGeocodes` | Unica.Core.Contracts.Models.GeoCode (object) | no | Fields: same as `Unica.Core.Contracts.Models.GeoCode` above. |
| `hotels[].contact` | Unica.Core.Contracts.Models.Contact (object) | no |  |
| `hotels[].contact.address` | Unica.Core.Contracts.Models.Address (object) | no |  |
| `hotels[].contact.address.line1` | string, nullable | no |  |
| `hotels[].contact.address.line2` | string, nullable | no |  |
| `hotels[].contact.address.city` | string, nullable | no |  |
| `hotels[].contact.address.code` | string, nullable | no |  |
| `hotels[].contact.address.locality` | string, nullable | no |  |
| `hotels[].contact.address.destinationCode` | string, nullable | no |  |
| `hotels[].contact.address.state` | string, nullable | no |  |
| `hotels[].contact.address.stateCode` | string, nullable | no |  |
| `hotels[].contact.address.country` | string, nullable | no |  |
| `hotels[].contact.address.countryCode` | string, nullable | no |  |
| `hotels[].contact.address.postalCode` | string, nullable | no |  |
| `hotels[].contact.address.locationIds` | array of string, nullable | no |  |
| `hotels[].contact.address.cityCode` | string, nullable | no |  |
| `hotels[].contact.address.cityLocationId` | string, nullable | no |  |
| `hotels[].contact.address.masterCityLocationName` | string, nullable | no |  |
| `hotels[].contact.address.airports` | array of Unica.Core.Contracts.Models.Airport (object), nullable | no |  |
| `hotels[].contact.address.airports[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.airports[].code` | string, nullable | no |  |
| `hotels[].contact.address.airports[].name` | string, nullable | no |  |
| `hotels[].contact.address.pointOfInterests` | array of Unica.Core.Contracts.Models.PoI (object), nullable | no |  |
| `hotels[].contact.address.pointOfInterests[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.pointOfInterests[].code` | string, nullable | no |  |
| `hotels[].contact.address.pointOfInterests[].name` | string, nullable | no |  |
| `hotels[].contact.address.connectedLocations` | array of Unica.Core.Contracts.Models.ConnectedLocation (object), nullable | no |  |
| `hotels[].contact.address.connectedLocations[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.connectedLocations[].code` | string, nullable | no |  |
| `hotels[].contact.address.connectedLocations[].name` | string, nullable | no |  |
| `hotels[].contact.address.connectedLocations[].type` | string, nullable | no |  |
| `hotels[].contact.address.trainStations` | array of Unica.Core.Contracts.Models.TrainStation (object), nullable | no |  |
| `hotels[].contact.address.trainStations[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.trainStations[].code` | string, nullable | no |  |
| `hotels[].contact.address.trainStations[].name` | string, nullable | no |  |
| `hotels[].contact.address.stadiums` | array of Unica.Core.Contracts.Models.Stadium (object), nullable | no |  |
| `hotels[].contact.address.stadiums[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.stadiums[].code` | string, nullable | no |  |
| `hotels[].contact.address.stadiums[].name` | string, nullable | no |  |
| `hotels[].contact.address.neighbourhoods` | array of Unica.Core.Contracts.Models.Neighbourhood (object), nullable | no |  |
| `hotels[].contact.address.neighbourhoods[].locationId` | integer (int32) | no |  |
| `hotels[].contact.address.neighbourhoods[].code` | string, nullable | no |  |
| `hotels[].contact.address.neighbourhoods[].name` | string, nullable | no |  |
| `hotels[].contact.address.airportCodes` | array of string, nullable | no |  |
| `hotels[].contact.phones` | array of string, nullable | no |  |
| `hotels[].contact.fax` | string, nullable | no |  |
| `hotels[].contact.emails` | array of string, nullable | no |  |
| `hotels[].contact.web` | string, nullable | no |  |
| `hotels[].contact.formattedAddress` | string, nullable | no |  |
| `hotels[].rating` | string, nullable | no |  |
| `hotels[].reviews` | array of Unica.Core.Contracts.Models.UserReview (object), nullable | no |  |
| `hotels[].reviews[].rating` | string, nullable | no |  |
| `hotels[].reviews[].count` | integer (int32), nullable | no |  |
| `hotels[].reviews[].ratingImage` | string, nullable | no |  |
| `hotels[].reviews[].provider` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews` | array of Unica.Core.Contracts.Models.GuestReview (object), nullable | no |  |
| `hotels[].reviews[].guestReviews[].reviewerName` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].source` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].title` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].text` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].rating` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].travelCompanion` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].category` | string, nullable | no |  |
| `hotels[].reviews[].guestReviews[].categoryId` | string, nullable | no |  |
| `hotels[].reviews[].categoryRatings` | array of Unica.Core.Contracts.Models.CategoryRating (object), nullable | no |  |
| `hotels[].reviews[].categoryRatings[].category` | string, nullable | no |  |
| `hotels[].reviews[].categoryRatings[].rating` | number (float) | no |  |
| `hotels[].reviews[].reviewsDistribution` | array of Unica.Core.Contracts.Models.ReviewDistribution (object), nullable | no |  |
| `hotels[].reviews[].reviewsDistribution[].stars` | string, nullable | no |  |
| `hotels[].reviews[].reviewsDistribution[].reviewsCount` | string, nullable | no |  |
| `hotels[].brandName` | string, nullable | no |  |
| `hotels[].brandCode` | string, nullable | no |  |
| `hotels[].chainCode` | string, nullable | no |  |
| `hotels[].chainName` | string, nullable | no |  |
| `hotels[].masterPropertyType` | string, nullable | no |  |
| `hotels[].propertyType` | string, nullable | no |  |
| `hotels[].facilities` | array of Unica.Core.Contracts.Models.Facility (object), nullable | no |  |
| `hotels[].facilities[].id` | integer (int32), nullable | no |  |
| `hotels[].facilities[].name` | string, nullable | no |  |
| `hotels[].facilities[].groupId` | integer (int32), nullable | no |  |
| `hotels[].facilities[].groupName` | string, nullable | no |  |
| `hotels[].facilities[].isChargeable` | boolean, nullable | no |  |
| `hotels[].heroImage` | string, nullable | no |  |
| `hotels[].providerHeroImageHref` | string, nullable | no |  |
| `hotels[].images` | array of Unica.Core.Contracts.Models.Image (object), nullable | no |  |
| `hotels[].images[].caption` | string, nullable | no |  |
| `hotels[].images[].category` | string, nullable | no |  |
| `hotels[].images[].masterCategory` | string, nullable | no |  |
| `hotels[].images[].links` | array of Unica.Core.Contracts.Models.Link (object), nullable | no |  |
| `hotels[].images[].links[].size` | Unica.Core.Contracts.Models.ImageSize (string) | no | Allowed: `Unknown`, `XS`, `Standard`, `XL`, `XXL` |
| `hotels[].images[].links[].providerHref` | string, nullable | no |  |
| `hotels[].images[].links[].disabled` | boolean | no |  |
| `hotels[].images[].links[].href` | string, nullable | no |  |
| `hotels[].images[].roomId` | array of string, nullable | no |  |
| `hotels[].media` | Unica.Core.Contracts.Models.Media (object) | no |  |
| `hotels[].media.videos` | array of Unica.Core.Contracts.Models.Video (object), nullable | no |  |
| `hotels[].media.videos[].link` | string, nullable | no |  |
| `hotels[].media.videos[].caption` | string, nullable | no |  |
| `hotels[].descriptions` | array of Unica.Core.Contracts.Models.Description (object), nullable | no |  |
| `hotels[].descriptions[].type` | string, nullable | no |  |
| `hotels[].descriptions[].text` | string, nullable | no |  |
| `hotels[].opinionatedFields` | array of string, nullable | no |  |
| `hotels[].dateEntered` | string, nullable | no |  |
| `hotels[].lastModified` | string, nullable | no |  |
| `hotels[].lastUpdatedOn` | string (date-time) | no |  |
| `hotels[].currency` | string, nullable | no |  |
| `hotels[].timeZone` | string, nullable | no |  |
| `hotels[].lastModifiedDateTime` | string (date-time) | no |  |
| `hotels[].checkin` | Unica.Core.Contracts.Models.CheckinInfo (object) | no |  |
| `hotels[].checkin.beginTime` | string, nullable | no |  |
| `hotels[].checkin.endTime` | string, nullable | no |  |
| `hotels[].checkin.instructions` | array of string, nullable | no |  |
| `hotels[].checkin.specialInstructions` | array of string, nullable | no |  |
| `hotels[].checkin.minAge` | integer (int32), nullable | no |  |
| `hotels[].languageCode` | string, nullable | no |  |
| `hotels[].checkout` | Unica.Core.Contracts.Models.CheckoutInfo (object) | no |  |
| `hotels[].checkout.time` | string, nullable | no |  |
| `hotels[].fees` | array of Unica.Core.Contracts.Models.Fee (object), nullable | no |  |
| `hotels[].fees[].type` | Unica.Core.Contracts.Models.FeeType (string) | no | Allowed: `Mandatory`, `Optional` |
| `hotels[].fees[].fees` | string, nullable | no |  |
| `hotels[].fees[].assignment` | string, nullable | no |  |
| `hotels[].fees[].frequency` | string, nullable | no |  |
| `hotels[].fees[].text` | string, nullable | no |  |
| `hotels[].policies` | array of Unica.Core.Contracts.Models.Policy (object), nullable | no |  |
| `hotels[].policies[].title` | string, nullable | no |  |
| `hotels[].policies[].text` | string, nullable | no |  |
| `hotels[].disabled` | boolean | no |  |
| `hotels[].matchSuspect` | boolean | no |  |
| `hotels[].rooms` | array of Unica.Core.Contracts.Models.Room (object), nullable | no |  |
| `hotels[].rooms[].roomId` | string, nullable | no |  |
| `hotels[].rooms[].type` | string, nullable | no |  |
| `hotels[].rooms[].roomCategory` | string, nullable | no |  |
| `hotels[].rooms[].occupancy` | string, nullable | no |  |
| `hotels[].rooms[].bedroomCount` | integer (int32), nullable | no |  |
| `hotels[].rooms[].description` | string, nullable | no |  |
| `hotels[].rooms[].websiteUri` | string, nullable | no |  |
| `hotels[].rooms[].officialWebsiteUrl` | string, nullable | no |  |
| `hotels[].rooms[].facilities` | array of Unica.Core.Contracts.Models.Facility (object), nullable | no | Fields: same as `Unica.Core.Contracts.Models.Facility` above. |
| `hotels[].rooms[].features` | array of string, nullable | no |  |
| `hotels[].rooms[].beds` | array of Unica.Core.Contracts.Models.Bed (object), nullable | no |  |
| `hotels[].rooms[].beds[].providerBedId` | string, nullable | no |  |
| `hotels[].rooms[].beds[].type` | string, nullable | no |  |
| `hotels[].rooms[].beds[].description` | string, nullable | no |  |
| `hotels[].rooms[].beds[].size` | string, nullable | no |  |
| `hotels[].rooms[].beds[].count` | integer (int32) | no |  |
| `hotels[].rooms[].area` | Unica.Core.Contracts.Models.RoomArea (object) | no |  |
| `hotels[].rooms[].area.squareMeters` | string, nullable | no |  |
| `hotels[].rooms[].area.squareFeet` | string, nullable | no |  |
| `hotels[].rooms[].area.text` | string, nullable | no |  |
| `hotels[].rooms[].images` | array of Unica.Core.Contracts.Models.Image (object), nullable | no | Fields: same as `Unica.Core.Contracts.Models.Image` above. |
| `hotels[].rooms[].views` | array of string, nullable | no |  |
| `hotels[].rooms[].maxGuestAllowed` | integer (int32), nullable | no |  |
| `hotels[].rooms[].maxAdultAllowed` | integer (int32), nullable | no |  |
| `hotels[].rooms[].maxChildrenAllowed` | integer (int32), nullable | no |  |
| `hotels[].pointOfInterests` | array of Unica.Core.Contracts.Models.PointOfInterest (object), nullable | no |  |
| `hotels[].pointOfInterests[].name` | string, nullable | no |  |
| `hotels[].pointOfInterests[].locationId` | integer (int32) | no |  |
| `hotels[].pointOfInterests[].type` | string, nullable | no |  |
| `hotels[].pointOfInterests[].distance` | string, nullable | no |  |
| `hotels[].pointOfInterests[].geocode` | string, nullable | no |  |
| `hotels[].pointOfInterests[].unit` | Unica.Core.Contracts.Models.DistanceUnit (string) | no | Allowed: `Km`, `Miles`, `Meters` |
| `hotels[].matchBy` | Unica.Core.Contracts.Models.HotelMatchBy (string) | no | Allowed: `None`, `NameAndGeoCode`, `NameAndAddress`, `PhoneNumber`, `ExternalMapping`, `ManualMapping`, `MachineLearning` |
| `hotels[].masterChainName` | string, nullable | no |  |
| `hotels[].masterChainCode` | string, nullable | no |  |
| `hotels[].masterBrandName` | string, nullable | no |  |
| `hotels[].masterBrandCode` | string, nullable | no |  |
| `hotels[].extMasterId` | string, nullable | no |  |
| `hotels[].popularityScore` | integer (int32) | no |  |
| `hotels[].hotelSummary` | string, nullable | no |  |
| `hotels[].runId` | string, nullable | no |  |
| `hotels[].translatedName` | string, nullable | no |  |
| `hotels[].translatedContact` | Unica.Core.Contracts.Models.Contact (object) | no | Fields: same as `Unica.Core.Contracts.Models.Contact` above. |
| `hotels[].contentScore` | integer (int32) | no |  |
| `hotels[].upKey` | string, nullable | no |  |
| `hotels[].licenseNumber` | string, nullable | no |  |
| `hotels[].attributes` | array of Unica.Core.Contracts.Models.KeyValue (object), nullable | no |  |
| `hotels[].attributes[].key` | string, nullable | no |  |
| `hotels[].attributes[].value` | string, nullable | no |  |
| `hotels[].attributes[].desc` | string, nullable | no |  |
| `hotels[].attributes[].isEncrypted` | boolean | no |  |
| `hotels[].attributes[].isMasked` | boolean | no |  |
| `hotels[].tags` | array of string, nullable | no |  |
| `hotels[].channelIds` | array of string, nullable | no |  |
| `hotels[].ratePlanTypes` | array of string, nullable | no |  |
| `hotels[].statistics` | array of Unica.Core.Contracts.Models.Statistics (object), nullable | no |  |
| `hotels[].statistics[].id` | integer (int32) | no |  |
| `hotels[].statistics[].name` | string, nullable | no |  |
| `hotels[].statistics[].value` | string, nullable | no |  |
| `hotels[].googlePlusCode` | string, nullable | no |  |
| `hotels[].isVerifiedCuratedHotel` | boolean, nullable | no |  |
| `hotels[].googlePlaceId` | string, nullable | no |  |
| `hotels[].isTopProperty` | boolean, nullable | no |  |
| `hotels[].downloaderType` | string, nullable | no |  |
| `hotels[].providerHotelId` | string, nullable | no |  |
| `hotels[].suspectRecycleCounter` | integer (int32) | no |  |
| `hotels[].apartmentId` | string, nullable | no |  |
| `hotels[].parsedAddress` | Unica.Core.Contracts.Models.ParsedAddress (object) | no |  |
| `hotels[].parsedAddress.houseNumber` | string, nullable | no |  |
| `hotels[].parsedAddress.streetName` | string, nullable | no |  |
| `hotels[].parsedAddress.postalCode` | string, nullable | no |  |
| `hotels[].parsedAddress.countryCode` | string, nullable | no |  |
| `hotels[].normalisedPhones` | array of string, nullable | no |  |
