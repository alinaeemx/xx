---
title: Get Provider Content by Provider Hotel IDs
section: Hotel Mapping / Provider Content
source_url: https://docs.vervotech.com/get-provider-content-by-provider-hotel-ids-16383703e0
openapi_operation: POST /api/3.0/content/GetProviderContentByProviderHotelIds
---

[![](https://assets.apidog.com/app/apidoc-image/custom/20250724/c2fe94cc-9ac1-4451-ba24-f28af08d7672.jpeg)

**Vervotech**](https://docs.vervotech.com/)

Ctrl+K

- Hotel Mapping
- Room Mapping

  - [Getting Started](../../../room-mapping/guides/getting-started.md "Getting Started")
  - [Choosing Your Integration Path](../../../room-mapping/guides/choosing-your-integration-path.md "Choosing Your Integration Path")
  - [Preparing Your Request Data](../../../room-mapping/guides/preparing-your-request-data.md "Preparing Your Request Data")
  - [Room Name and Description Guidelines](../../../room-mapping/guides/room-name-and-description-guidelines.md "Room Name and Description Guidelines")
  - [Integration Guidelines and Go Live](../../../room-mapping/guides/integration-guidelines-and-go-live.md "Integration Guidelines and Go Live")
  - [Room Mapping Customizations](../../../room-mapping/guides/room-mapping-customizations.md "Room Mapping Customizations")
  - [Service Limits](../../../room-mapping/guides/service-limits.md "Service Limits")
  - [Preparing Your Files](../../../room-mapping/guides/preparing-your-files.md "Preparing Your Files")
  - [How Supplier Content Is Standardised](../../../room-mapping/guides/how-supplier-content-is-standardised.md "How Supplier Content Is Standardised")
  - [FAQ](../../../room-mapping/guides/faq.md "FAQ")
  - [References](../../../room-mapping/guides/references.md "References")
  - Mapping API

    - [Map Rooms](../../../room-mapping/endpoints/mapping-api/map-rooms.md)
    - [Get Master Room Amenities](../../../room-mapping/endpoints/mapping-api/get-master-room-amenities.md)
    - [Get Master Room Attributes](../../../room-mapping/endpoints/mapping-api/get-master-room-attributes.md)
    - [Get Provider Names](../../../room-mapping/endpoints/mapping-api/get-provider-names.md)
    - [Get All Provider Names](../../../room-mapping/endpoints/mapping-api/get-all-provider-names.md)
  - Async Room Mapping API

    - [Get Async Room Mapping Response](../../../room-mapping/endpoints/async-room-mapping-api/get-async-room-mapping-response.md)
    - [Map Large Rooms Async](../../../room-mapping/endpoints/async-room-mapping-api/map-large-rooms-async.md)
  - Board Basis Mappings

    - [Get All Master Board Basis](../../../room-mapping/endpoints/board-basis-mappings/get-all-master-board-basis.md)
    - [Map Board Basis](../../../room-mapping/endpoints/board-basis-mappings/map-board-basis.md)
  - File Based Room Mapping (Offline)

    - [Download Mapped File Or Sample File](../../../room-mapping/endpoints/file-based-room-mapping-offline/download-mapped-file-or-sample-file.md)
    - [Submit Rooms File](../../../room-mapping/endpoints/file-based-room-mapping-offline/submit-rooms-file.md)
    - [Get File Mapping Status](../../../room-mapping/endpoints/file-based-room-mapping-offline/get-file-mapping-status.md)
- Schemas

  - Schemas
  - Response
    - [GetMasterHotelBrandsResponse](https://docs.vervotech.com/getmasterhotelbrandsresponse-6503775d0 "GetMasterHotelBrandsResponse")
    - [GetMasterPropertyTypesResponse](https://docs.vervotech.com/getmasterpropertytypesresponse-6503776d0 "GetMasterPropertyTypesResponse")
    - [GetMasterCountriesResponse](https://docs.vervotech.com/getmastercountriesresponse-6503777d0 "GetMasterCountriesResponse")
    - [FacilityGroupFixtures](https://docs.vervotech.com/facilitygroupfixtures-6503778d0 "FacilityGroupFixtures")
    - [GetMasterHotelChainsResponse](https://docs.vervotech.com/getmasterhotelchainsresponse-6503779d0 "GetMasterHotelChainsResponse")
  - [GetMasterHotelBrandsResponse1](https://docs.vervotech.com/getmasterhotelbrandsresponse1-10165264d0 "GetMasterHotelBrandsResponse1")
  - [GetMasterPropertyTypesResponse2](https://docs.vervotech.com/getmasterpropertytypesresponse2-10165265d0 "GetMasterPropertyTypesResponse2")
  - [GetMasterCountriesResponse3](https://docs.vervotech.com/getmastercountriesresponse3-10165266d0 "GetMasterCountriesResponse3")
  - [FacilityGroupFixtures4](https://docs.vervotech.com/facilitygroupfixtures4-10165267d0 "FacilityGroupFixtures4")
  - [GetMasterHotelChainsResponse5](https://docs.vervotech.com/getmasterhotelchainsresponse5-10165268d0 "GetMasterHotelChainsResponse5")
  - [GetMasterHotelBrandsResponse2](https://docs.vervotech.com/getmasterhotelbrandsresponse2-11421523d0 "GetMasterHotelBrandsResponse2")
  - [GetMasterPropertyTypesResponse3](https://docs.vervotech.com/getmasterpropertytypesresponse3-11421524d0 "GetMasterPropertyTypesResponse3")
  - [GetMasterCountriesResponse4](https://docs.vervotech.com/getmastercountriesresponse4-11421525d0 "GetMasterCountriesResponse4")
  - [PropertyContent400Error](https://docs.vervotech.com/propertycontent400error-6503796d0 "PropertyContent400Error")
  - [FacilityGroupFixtures5](https://docs.vervotech.com/facilitygroupfixtures5-11421526d0 "FacilityGroupFixtures5")
  - [PropertyContent404Error](https://docs.vervotech.com/propertycontent404error-6503797d0 "PropertyContent404Error")
  - [GetMasterHotelChainsResponse6](https://docs.vervotech.com/getmasterhotelchainsresponse6-11421527d0 "GetMasterHotelChainsResponse6")
  - [HotelChain404Error](https://docs.vervotech.com/hotelchain404error-6503798d0 "HotelChain404Error")
  - [MasterCountry404Error](https://docs.vervotech.com/mastercountry404error-6503799d0 "MasterCountry404Error")
  - [BucketFolderNotFound](https://docs.vervotech.com/bucketfoldernotfound-6503800d0 "BucketFolderNotFound")
  - [ProviderNames404Error](https://docs.vervotech.com/providernames404error-6503801d0 "ProviderNames404Error")
  - [PropertyType404Error](https://docs.vervotech.com/propertytype404error-6503802d0 "PropertyType404Error")
  - [Error401](https://docs.vervotech.com/error401-6503803d0 "Error401")
  - [Error403](https://docs.vervotech.com/error403-6503804d0 "Error403")
  - [Error426](https://docs.vervotech.com/error426-6503805d0 "Error426")
  - [Error500](https://docs.vervotech.com/error500-6503806d0 "Error500")
  - [Error503](https://docs.vervotech.com/error503-6503807d0 "Error503")
  - [Facility404Error](https://docs.vervotech.com/facility404error-6503808d0 "Facility404Error")
  - [TotalHotelsCount404Error](https://docs.vervotech.com/totalhotelscount404error-6503809d0 "TotalHotelsCount404Error")
  - [Location404Error](https://docs.vervotech.com/location404error-6503811d0 "Location404Error")
  - [Location400Error](https://docs.vervotech.com/location400error-6503812d0 "Location400Error")
  - [GetMasterHotelBrandsResponse3](https://docs.vervotech.com/getmasterhotelbrandsresponse3-12862245d0 "GetMasterHotelBrandsResponse3")
  - [GetMasterPropertyTypesResponse4](https://docs.vervotech.com/getmasterpropertytypesresponse4-12862246d0 "GetMasterPropertyTypesResponse4")
  - [GetMasterCountriesResponse5](https://docs.vervotech.com/getmastercountriesresponse5-12862247d0 "GetMasterCountriesResponse5")
  - [FacilityGroupFixtures6](https://docs.vervotech.com/facilitygroupfixtures6-12862248d0 "FacilityGroupFixtures6")
  - [GetMasterHotelChainsResponse7](https://docs.vervotech.com/getmasterhotelchainsresponse7-12862249d0 "GetMasterHotelChainsResponse7")
  - [Status](https://docs.vervotech.com/status-6503742d0 "Status")
  - [Message](https://docs.vervotech.com/message-6503743d0 "Message")
  - [StatusCode](https://docs.vervotech.com/statuscode-6503744d0 "StatusCode")
  - [ResumeKey](https://docs.vervotech.com/resumekey-6503764d0 "ResumeKey")
  - [Tag](https://docs.vervotech.com/tag-6503768d0 "Tag")
  - [GetHotelsByLocationIdRes](https://docs.vervotech.com/gethotelsbylocationidres-6503772d0 "GetHotelsByLocationIdRes")
  - [GetHotelsByPolygonRes](https://docs.vervotech.com/gethotelsbypolygonres-6503773d0 "GetHotelsByPolygonRes")
  - [Unica.Core.Contracts.Models.DownloadStatsStatus](https://docs.vervotech.com/unica-core-contracts-models-downloadstatsstatus-8187485d0 "Unica.Core.Contracts.Models.DownloadStatsStatus")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelContentField](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelcontentfield-8187495d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelContentField")
  - [PropertyTypes](https://docs.vervotech.com/propertytypes-6503759d0 "PropertyTypes")
  - [schema1](https://docs.vervotech.com/schema1-6503769d0 "schema1")
  - [schema3](https://docs.vervotech.com/schema3-6503771d0 "schema3")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingType](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-providermappingtype-8187519d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingType")
  - [Unica.Core.Contracts.Models.ImageSize](https://docs.vervotech.com/unica-core-contracts-models-imagesize-8187523d0 "Unica.Core.Contracts.Models.ImageSize")
  - [Unica.DataContracts.Common.DistanceUnit](https://docs.vervotech.com/unica-datacontracts-common-distanceunit-8187551d0 "Unica.DataContracts.Common.DistanceUnit")
  - [Unica.DataContracts.Common.FeeType](https://docs.vervotech.com/unica-datacontracts-common-feetype-8187554d0 "Unica.DataContracts.Common.FeeType")
  - [Unica.DataContracts.Common.ImageSize](https://docs.vervotech.com/unica-datacontracts-common-imagesize-8187558d0 "Unica.DataContracts.Common.ImageSize")
  - [Unica.Services.CoreService.Models.GetProviderMappingMappingRq](https://docs.vervotech.com/unica-services-coreservice-models-getprovidermappingmappingrq-8187572d0 "Unica.Services.CoreService.Models.GetProviderMappingMappingRq")
  - [Countries](https://docs.vervotech.com/countries-6503761d0 "Countries")
  - [KeyValue](https://docs.vervotech.com/keyvalue-6778617d0 "KeyValue")
  - [ProviderFacility](https://docs.vervotech.com/providerfacility-6778618d0 "ProviderFacility")
  - [GenericResponse](https://docs.vervotech.com/genericresponse-6503780d0 "GenericResponse")
  - [ProviderHotelIdentifier](https://docs.vervotech.com/providerhotelidentifier-6503736d0 "ProviderHotelIdentifier")
  - [GetUnmappedHotelsResponse](https://docs.vervotech.com/getunmappedhotelsresponse-6503781d0 "GetUnmappedHotelsResponse")
  - [GetMasterHotelChainsResponse](https://docs.vervotech.com/getmasterhotelchainsresponse-6503737d0 "GetMasterHotelChainsResponse")
  - [GetUnmappedHotelsV2Response](https://docs.vervotech.com/getunmappedhotelsv2response-6503782d0 "GetUnmappedHotelsV2Response")
  - [GetCuratedContentResponse](https://docs.vervotech.com/getcuratedcontentresponse-6503785d0 "GetCuratedContentResponse")
  - [ErrorResponse](https://docs.vervotech.com/errorresponse-6778625d0 "ErrorResponse")
  - [Bed](https://docs.vervotech.com/bed-6503741d0 "Bed")
  - [GetUpdatedCuratedContentResponse](https://docs.vervotech.com/getupdatedcuratedcontentresponse-6503786d0 "GetUpdatedCuratedContentResponse")
  - [ReviewMappingsofBookedHotelsResponse](https://docs.vervotech.com/reviewmappingsofbookedhotelsresponse-6503788d0 "ReviewMappingsofBookedHotelsResponse")
  - [GetProviderMappingResponse](https://docs.vervotech.com/getprovidermappingresponse-6503789d0 "GetProviderMappingResponse")
  - [GetProviderMappingByProviderResponse](https://docs.vervotech.com/getprovidermappingbyproviderresponse-6503790d0 "GetProviderMappingByProviderResponse")
  - [GetMappingHistoryByRunIdResponse](https://docs.vervotech.com/getmappinghistorybyrunidresponse-6503791d0 "GetMappingHistoryByRunIdResponse")
  - [CategoryRating](https://docs.vervotech.com/categoryrating-6503747d0 "CategoryRating")
  - [GetMasterHotelBrandsResponse](https://docs.vervotech.com/getmasterhotelbrandsresponse-6503756d0 "GetMasterHotelBrandsResponse")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentByProviderIdsReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getprovidercontentbyprovideridsreq-8187504d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentByProviderIdsReq")
  - [GetMasterPropertyTypesResponse](https://docs.vervotech.com/getmasterpropertytypesresponse-6503758d0 "GetMasterPropertyTypesResponse")
  - [GetMasterCountriesResponse](https://docs.vervotech.com/getmastercountriesresponse-6503760d0 "GetMasterCountriesResponse")
  - [Error](https://docs.vervotech.com/error-6503765d0 "Error")
  - [LocationsRS](https://docs.vervotech.com/locationsrs-6503810d0 "LocationsRS")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderHotelMappings](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-providerhotelmappings-8187516d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderHotelMappings")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ReviewBookedHotelsReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-reviewbookedhotelsreq-8187520d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ReviewBookedHotelsReq")
  - [Unica.Core.Contracts.Models.MasterTags.Tags](https://docs.vervotech.com/unica-core-contracts-models-mastertags-tags-8187531d0 "Unica.Core.Contracts.Models.MasterTags.Tags")
  - [Unica.Core.Contracts.Models.ProviderHotelIdentifier](https://docs.vervotech.com/unica-core-contracts-models-providerhotelidentifier-8187536d0 "Unica.Core.Contracts.Models.ProviderHotelIdentifier")
  - [Unica.DataContracts.Common.CategoryRating](https://docs.vervotech.com/unica-datacontracts-common-categoryrating-8187546d0 "Unica.DataContracts.Common.CategoryRating")
  - [Unica.DataContracts.Common.CheckoutInfo](https://docs.vervotech.com/unica-datacontracts-common-checkoutinfo-8187548d0 "Unica.DataContracts.Common.CheckoutInfo")
  - [Unica.DataContracts.Common.Description](https://docs.vervotech.com/unica-datacontracts-common-description-8187550d0 "Unica.DataContracts.Common.Description")
  - [Unica.DataContracts.Common.GeoCode](https://docs.vervotech.com/unica-datacontracts-common-geocode-8187555d0 "Unica.DataContracts.Common.GeoCode")
  - [Unica.DataContracts.Common.Link](https://docs.vervotech.com/unica-datacontracts-common-link-8187560d0 "Unica.DataContracts.Common.Link")
  - [Unica.DataContracts.Common.Policy](https://docs.vervotech.com/unica-datacontracts-common-policy-8187562d0 "Unica.DataContracts.Common.Policy")
  - [Unica.Core.Contracts.Location.MasterLocationRes](https://docs.vervotech.com/unica-core-contracts-location-masterlocationres-8187475d0 "Unica.Core.Contracts.Location.MasterLocationRes")
  - [Unica.DataContracts.Common.ReviewDistribution](https://docs.vervotech.com/unica-datacontracts-common-reviewdistribution-8187563d0 "Unica.DataContracts.Common.ReviewDistribution")
  - [GetMappingsCountRes](https://docs.vervotech.com/getmappingscountres-6503774d0 "GetMappingsCountRes")
  - [Unica.Core.Contracts.Models.Airport](https://docs.vervotech.com/unica-core-contracts-models-airport-8187476d0 "Unica.Core.Contracts.Models.Airport")
  - [Unica.Core.Contracts.Models.ApiResponse](https://docs.vervotech.com/unica-core-contracts-models-apiresponse-8187477d0 "Unica.Core.Contracts.Models.ApiResponse")
  - [Unica.Core.Contracts.Models.Billing.AccountUsageBalance](https://docs.vervotech.com/unica-core-contracts-models-billing-accountusagebalance-8187479d0 "Unica.Core.Contracts.Models.Billing.AccountUsageBalance")
  - [Unica.Core.Contracts.Models.Billing.BilllingHistory](https://docs.vervotech.com/unica-core-contracts-models-billing-billlinghistory-8187481d0 "Unica.Core.Contracts.Models.Billing.BilllingHistory")
  - [Unica.Core.Contracts.Models.ConnectedLocation](https://docs.vervotech.com/unica-core-contracts-models-connectedlocation-8187483d0 "Unica.Core.Contracts.Models.ConnectedLocation")
  - [Unica.Core.Contracts.Models.Facility](https://docs.vervotech.com/unica-core-contracts-models-facility-8187486d0 "Unica.Core.Contracts.Models.Facility")
  - [AsyncRoomMappingResponse](https://docs.vervotech.com/asyncroommappingresponse-8267066d0 "AsyncRoomMappingResponse")
  - [GetMappingStatisticsResponse](https://docs.vervotech.com/getmappingstatisticsresponse-6503787d0 "GetMappingStatisticsResponse")
  - [Unica.Core.Contracts.Models.GetAllHotelBrandsRes](https://docs.vervotech.com/unica-core-contracts-models-getallhotelbrandsres-8187488d0 "Unica.Core.Contracts.Models.GetAllHotelBrandsRes")
  - [Unica.Core.Contracts.Models.GetAllHotelChainsRes](https://docs.vervotech.com/unica-core-contracts-models-getallhotelchainsres-8187489d0 "Unica.Core.Contracts.Models.GetAllHotelChainsRes")
  - [Unica.Core.Contracts.Models.GetAllMasterTagsResV3](https://docs.vervotech.com/unica-core-contracts-models-getallmastertagsresv3-8187490d0 "Unica.Core.Contracts.Models.GetAllMasterTagsResV3")
  - [Unica.Core.Contracts.Models.GetMappingHistoryReq](https://docs.vervotech.com/unica-core-contracts-models-getmappinghistoryreq-8187492d0 "Unica.Core.Contracts.Models.GetMappingHistoryReq")
  - [Facility](https://docs.vervotech.com/facility-6503748d0 "Facility")
  - [NearByLocation](https://docs.vervotech.com/nearbylocation-6503749d0 "NearByLocation")
  - [TrainStations](https://docs.vervotech.com/trainstations-6503750d0 "TrainStations")
  - [StartMappingByFtpFolderResponse](https://docs.vervotech.com/startmappingbyftpfolderresponse-6503795d0 "StartMappingByFtpFolderResponse")
  - [PointOfInterests](https://docs.vervotech.com/pointofinterests-6503751d0 "PointOfInterests")
  - [ConnectedLocations](https://docs.vervotech.com/connectedlocations-6503752d0 "ConnectedLocations")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetCuratedContentWithLocationRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getcuratedcontentwithlocationres-8187499d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetCuratedContentWithLocationRes")
  - [Neighbourhoods](https://docs.vervotech.com/neighbourhoods-6503753d0 "Neighbourhoods")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMappingByProviderRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getmappingbyproviderres-8187500d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMappingByProviderRes")
  - [Stadiums](https://docs.vervotech.com/stadiums-6503754d0 "Stadiums")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMasterFacilityGroups](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getmasterfacilitygroups-8187502d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMasterFacilityGroups")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getprovidercontentres-8187506d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getunmappedproviderhotelsres-8187508d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.MasterFacilityGroups](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-masterfacilitygroups-8187514d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.MasterFacilityGroups")
  - [Unica.Core.Contracts.Models.KeyValue](https://docs.vervotech.com/unica-core-contracts-models-keyvalue-8187524d0 "Unica.Core.Contracts.Models.KeyValue")
  - [Unica.Core.Contracts.Models.Link](https://docs.vervotech.com/unica-core-contracts-models-link-8187525d0 "Unica.Core.Contracts.Models.Link")
  - [Unica.Core.Contracts.Models.MappingStatsRes](https://docs.vervotech.com/unica-core-contracts-models-mappingstatsres-8187527d0 "Unica.Core.Contracts.Models.MappingStatsRes")
  - [Unica.Core.Contracts.Models.MasterChain.HotelBrand](https://docs.vervotech.com/unica-core-contracts-models-masterchain-hotelbrand-8187528d0 "Unica.Core.Contracts.Models.MasterChain.HotelBrand")
  - [Unica.Core.Contracts.Models.MasterChain.HotelChain](https://docs.vervotech.com/unica-core-contracts-models-masterchain-hotelchain-8187529d0 "Unica.Core.Contracts.Models.MasterChain.HotelChain")
  - [Unica.Core.Contracts.Models.Neighbourhood](https://docs.vervotech.com/unica-core-contracts-models-neighbourhood-8187532d0 "Unica.Core.Contracts.Models.Neighbourhood")
  - [Unica.Core.Contracts.Models.PoI](https://docs.vervotech.com/unica-core-contracts-models-poi-8187533d0 "Unica.Core.Contracts.Models.PoI")
  - [Unica.Core.Contracts.Models.ProviderHotelHistoryRes](https://docs.vervotech.com/unica-core-contracts-models-providerhotelhistoryres-8187535d0 "Unica.Core.Contracts.Models.ProviderHotelHistoryRes")
  - [Unica.Core.Contracts.Models.RoomArea](https://docs.vervotech.com/unica-core-contracts-models-roomarea-8187540d0 "Unica.Core.Contracts.Models.RoomArea")
  - [Unica.Core.Contracts.Models.Stadium](https://docs.vervotech.com/unica-core-contracts-models-stadium-8187541d0 "Unica.Core.Contracts.Models.Stadium")
  - [Unica.Core.Contracts.Models.TrainStation](https://docs.vervotech.com/unica-core-contracts-models-trainstation-8187542d0 "Unica.Core.Contracts.Models.TrainStation")
  - [Unica.DataContracts.Common.Facility](https://docs.vervotech.com/unica-datacontracts-common-facility-8187552d0 "Unica.DataContracts.Common.Facility")
  - [Unica.DataContracts.Common.Fee](https://docs.vervotech.com/unica-datacontracts-common-fee-8187553d0 "Unica.DataContracts.Common.Fee")
  - [Unica.DataContracts.Common.KeyValue](https://docs.vervotech.com/unica-datacontracts-common-keyvalue-8187559d0 "Unica.DataContracts.Common.KeyValue")
  - [Unica.DataContracts.Common.RoomArea](https://docs.vervotech.com/unica-datacontracts-common-roomarea-8187565d0 "Unica.DataContracts.Common.RoomArea")
  - [Unica.DataContracts.Common.Statistics](https://docs.vervotech.com/unica-datacontracts-common-statistics-8187566d0 "Unica.DataContracts.Common.Statistics")
  - [Unica.Core.Contracts.Location.MasterLocationListRes](https://docs.vervotech.com/unica-core-contracts-location-masterlocationlistres-8187474d0 "Unica.Core.Contracts.Location.MasterLocationListRes")
  - [Unica.Core.Contracts.Models.Bed](https://docs.vervotech.com/unica-core-contracts-models-bed-8187478d0 "Unica.Core.Contracts.Models.Bed")
  - [LocationByPolygonRequest](https://docs.vervotech.com/locationbypolygonrequest-6503734d0 "LocationByPolygonRequest")
  - [ProviderHotelIdentifiers](https://docs.vervotech.com/providerhotelidentifiers-6503735d0 "ProviderHotelIdentifiers")
  - [Unica.Core.Contracts.Models.Billing.UsageBalanceDetails](https://docs.vervotech.com/unica-core-contracts-models-billing-usagebalancedetails-8187482d0 "Unica.Core.Contracts.Models.Billing.UsageBalanceDetails")
  - [RoomMappingWarning](https://docs.vervotech.com/roommappingwarning-18188875d0 "RoomMappingWarning")
  - [HotelProviderIdentifier](https://docs.vervotech.com/hotelprovideridentifier-6503740d0 "HotelProviderIdentifier")
  - [Unica.Core.Contracts.Models.GetAllCountriesResV3](https://docs.vervotech.com/unica-core-contracts-models-getallcountriesresv3-8187487d0 "Unica.Core.Contracts.Models.GetAllCountriesResV3")
  - [Unica.Core.Contracts.Models.GetAllPropertyTypesRes](https://docs.vervotech.com/unica-core-contracts-models-getallpropertytypesres-8187491d0 "Unica.Core.Contracts.Models.GetAllPropertyTypesRes")
  - [GuestReview](https://docs.vervotech.com/guestreview-6503746d0 "GuestReview")
  - [GetProviderNamesResponse](https://docs.vervotech.com/getprovidernamesresponse-6503792d0 "GetProviderNamesResponse")
  - [Unica.Core.Contracts.Models.GetMappingsCountRes](https://docs.vervotech.com/unica-core-contracts-models-getmappingscountres-8187493d0 "Unica.Core.Contracts.Models.GetMappingsCountRes")
  - [GetAllVervotechIdsResponse](https://docs.vervotech.com/getallvervotechidsresponse-6503794d0 "GetAllVervotechIdsResponse")
  - [Unica.Core.Contracts.Models.GetProviderMappingStatsRS](https://docs.vervotech.com/unica-core-contracts-models-getprovidermappingstatsrs-8187494d0 "Unica.Core.Contracts.Models.GetProviderMappingStatsRS")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.CreateUnmappedProviderHotelsFileReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-createunmappedproviderhotelsfilereq-8187496d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.CreateUnmappedProviderHotelsFileReq")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetCuratedContentByVervotechIdsReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getcuratedcontentbyvervotechidsreq-8187498d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetCuratedContentByVervotechIdsReq")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMappingsRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getmappingsres-8187501d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetMappingsRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getunmappedproviderhotelsreq-8187507d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsReq")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsV2Req](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getunmappedproviderhotelsv2req-8187509d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsV2Req")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsV2Res](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getunmappedproviderhotelsv2res-8187510d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUnmappedProviderHotelsV2Res")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUpdatedCuratedContentRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getupdatedcuratedcontentres-8187511d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetUpdatedCuratedContentRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetVervotechIdsRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getvervotechidsres-8187512d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetVervotechIdsRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.HotelProviderIdentifierV3](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-hotelprovideridentifierv3-8187513d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.HotelProviderIdentifierV3")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderHotelIdsRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-providerhotelidsres-8187515d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderHotelIdsRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMapping](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-providermapping-8187517d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMapping")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-providermappingres-8187518d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderMappingRes")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.StartMappingByFtpFolderRes](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-startmappingbyftpfolderres-8187521d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.StartMappingByFtpFolderRes")
  - [Unica.Core.Contracts.Models.Image](https://docs.vervotech.com/unica-core-contracts-models-image-8187522d0 "Unica.Core.Contracts.Models.Image")
  - [Unica.DataContracts.Common.Bed](https://docs.vervotech.com/unica-datacontracts-common-bed-8187545d0 "Unica.DataContracts.Common.Bed")
  - [Unica.DataContracts.Common.Contact](https://docs.vervotech.com/unica-datacontracts-common-contact-8187549d0 "Unica.DataContracts.Common.Contact")
  - [Unica.DataContracts.Common.Image](https://docs.vervotech.com/unica-datacontracts-common-image-8187557d0 "Unica.DataContracts.Common.Image")
  - [Unica.DataContracts.Common.PointOfInterest](https://docs.vervotech.com/unica-datacontracts-common-pointofinterest-8187561d0 "Unica.DataContracts.Common.PointOfInterest")
  - [RoomMappingRequest](https://docs.vervotech.com/roommappingrequest-6778620d0 "RoomMappingRequest")
  - [Unica.Host.Web.Controllers.GetProviderNamesRes](https://docs.vervotech.com/unica-host-web-controllers-getprovidernamesres-8187571d0 "Unica.Host.Web.Controllers.GetProviderNamesRes")
  - [HotelChains](https://docs.vervotech.com/hotelchains-6503738d0 "HotelChains")
  - [LocationMapping](https://docs.vervotech.com/locationmapping-6503755d0 "LocationMapping")
  - [HotelBrands](https://docs.vervotech.com/hotelbrands-6503757d0 "HotelBrands")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentByVervotechIdsReq](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getprovidercontentbyvervotechidsreq-8187505d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetProviderContentByVervotechIdsReq")
  - [schema2](https://docs.vervotech.com/schema2-6503770d0 "schema2")
  - [Unica.Core.Contracts.Models.VerifyMapping](https://docs.vervotech.com/unica-core-contracts-models-verifymapping-8187543d0 "Unica.Core.Contracts.Models.VerifyMapping")
  - [Unica.DataContracts.Common.CheckinInfo](https://docs.vervotech.com/unica-datacontracts-common-checkininfo-8187547d0 "Unica.DataContracts.Common.CheckinInfo")
  - [Unica.DataContracts.Common.GuestReview](https://docs.vervotech.com/unica-datacontracts-common-guestreview-8187556d0 "Unica.DataContracts.Common.GuestReview")
  - [Unica.DataContracts.Common.UserReview](https://docs.vervotech.com/unica-datacontracts-common-userreview-8187567d0 "Unica.DataContracts.Common.UserReview")
  - [Unica.Services.CoreService.Models.HotelMappingReq](https://docs.vervotech.com/unica-services-coreservice-models-hotelmappingreq-8187573d0 "Unica.Services.CoreService.Models.HotelMappingReq")
  - [HotelMapping](https://docs.vervotech.com/hotelmapping-6503739d0 "HotelMapping")
  - [NewHotelMapping](https://docs.vervotech.com/newhotelmapping-14642380d0 "NewHotelMapping")
  - [UpdatedHotelMapping](https://docs.vervotech.com/updatedhotelmapping-14642381d0 "UpdatedHotelMapping")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetOSMLocationsRQ](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-getosmlocationsrq-8187503d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.GetOSMLocationsRQ")
  - [DeletedHotelMapping](https://docs.vervotech.com/deletedhotelmapping-14642382d0 "DeletedHotelMapping")
  - [Unica.Core.Contracts.Models.MasterLocation.LocationMappingRes](https://docs.vervotech.com/unica-core-contracts-models-masterlocation-locationmappingres-8187530d0 "Unica.Core.Contracts.Models.MasterLocation.LocationMappingRes")
  - [Unica.Core.Contracts.Models.ProviderHotelHistory](https://docs.vervotech.com/unica-core-contracts-models-providerhotelhistory-8187534d0 "Unica.Core.Contracts.Models.ProviderHotelHistory")
  - [Unica.DataContracts.Common.Address](https://docs.vervotech.com/unica-datacontracts-common-address-8187544d0 "Unica.DataContracts.Common.Address")
  - [Unica.DataContracts.Common.Room](https://docs.vervotech.com/unica-datacontracts-common-room-8187564d0 "Unica.DataContracts.Common.Room")
  - [ReviewHotels](https://docs.vervotech.com/reviewhotels-6503730d0 "ReviewHotels")
  - [ReviewMappingsofBookedHotelsRequest](https://docs.vervotech.com/reviewmappingsofbookedhotelsrequest-6503733d0 "ReviewMappingsofBookedHotelsRequest")
  - [Unica.Core.Contracts.Models.Billing.BillingEntry](https://docs.vervotech.com/unica-core-contracts-models-billing-billingentry-8187480d0 "Unica.Core.Contracts.Models.Billing.BillingEntry")
  - [MappedRoomRate](https://docs.vervotech.com/mappedroomrate-6778623d0 "MappedRoomRate")
  - [GetMasterRoomAmenitiesResponse](https://docs.vervotech.com/getmasterroomamenitiesresponse-6778621d0 "GetMasterRoomAmenitiesResponse")
  - [GetProviderContentResponse](https://docs.vervotech.com/getprovidercontentresponse-6503783d0 "GetProviderContentResponse")
  - [GetProviderContentByHotelIdsResponse](https://docs.vervotech.com/getprovidercontentbyhotelidsresponse-6503784d0 "GetProviderContentByHotelIdsResponse")
  - [Room](https://docs.vervotech.com/room-6503762d0 "Room")
  - [Unica.Core.Contracts.Models.ProviderMappingStats](https://docs.vervotech.com/unica-core-contracts-models-providermappingstats-8187537d0 "Unica.Core.Contracts.Models.ProviderMappingStats")
  - [Locations](https://docs.vervotech.com/locations-6503763d0 "Locations")
  - [Unica.DataContracts.MasterLocation.MasterLocation](https://docs.vervotech.com/unica-datacontracts-masterlocation-masterlocation-8187570d0 "Unica.DataContracts.MasterLocation.MasterLocation")
  - [Unica.Core.Contracts.Models.Room](https://docs.vervotech.com/unica-core-contracts-models-room-8187539d0 "Unica.Core.Contracts.Models.Room")
  - [RoomMappingBody2](https://docs.vervotech.com/roommappingbody2-6778616d0 "RoomMappingBody2")
  - [ProviderMappingsStats](https://docs.vervotech.com/providermappingsstats-6503731d0 "ProviderMappingsStats")
  - [GetMasterRoomAttributesResponse](https://docs.vervotech.com/getmasterroomattributesresponse-6778622d0 "GetMasterRoomAttributesResponse")
  - [FacilityGroupFixtures](https://docs.vervotech.com/facilitygroupfixtures-6503745d0 "FacilityGroupFixtures")
  - [GetProviderHotelIdsByVervotechIdResponse](https://docs.vervotech.com/getproviderhotelidsbyvervotechidresponse-6503793d0 "GetProviderHotelIdsByVervotechIdResponse")
  - [RoomMappingBody](https://docs.vervotech.com/roommappingbody-6778615d0 "RoomMappingBody")
  - [Unica.Core.Contracts.Models.MappingStats](https://docs.vervotech.com/unica-core-contracts-models-mappingstats-8187526d0 "Unica.Core.Contracts.Models.MappingStats")
  - [MappingsStats](https://docs.vervotech.com/mappingsstats-6503732d0 "MappingsStats")
  - [HotelsByLocationIdRes](https://docs.vervotech.com/hotelsbylocationidres-6503767d0 "HotelsByLocationIdRes")
  - [UnmappedHotelContent](https://docs.vervotech.com/unmappedhotelcontent-6503766d0 "UnmappedHotelContent")
  - [Unica.DataContracts.HotelMappingV3.DTORawMapHotel](https://docs.vervotech.com/unica-datacontracts-hotelmappingv3-dtorawmaphotel-8187568d0 "Unica.DataContracts.HotelMappingV3.DTORawMapHotel")
  - [ProviderRoomContent](https://docs.vervotech.com/providerroomcontent-6778619d0 "ProviderRoomContent")
  - [Unica.DataContracts.HotelMappingV3.ProviderHotel](https://docs.vervotech.com/unica-datacontracts-hotelmappingv3-providerhotel-8187569d0 "Unica.DataContracts.HotelMappingV3.ProviderHotel")
  - [RoomMappingResponse2](https://docs.vervotech.com/roommappingresponse2-6778624d0 "RoomMappingResponse2")
  - [HotelContent](https://docs.vervotech.com/hotelcontent-6503727d0 "HotelContent")
  - [Unica.Core.Contracts.Models.RawMapHotel](https://docs.vervotech.com/unica-core-contracts-models-rawmaphotel-8187538d0 "Unica.Core.Contracts.Models.RawMapHotel")
  - [CuratedHotels](https://docs.vervotech.com/curatedhotels-6503728d0 "CuratedHotels")
  - [CuratedHotelsWithLocationContent](https://docs.vervotech.com/curatedhotelswithlocationcontent-6503729d0 "CuratedHotelsWithLocationContent")
  - [Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.CuratedHotelWithLocationMapping](https://docs.vervotech.com/unica-core-contracts-models-hotelsapi-hotelmappingv3-curatedhotelwithlocationmapping-8187497d0 "Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.CuratedHotelWithLocationMapping")
  - [Unica.Core.Contracts.Models.DownloadStats](https://docs.vervotech.com/unica-core-contracts-models-downloadstats-8187484d0 "Unica.Core.Contracts.Models.DownloadStats")

# Get Provider Content by Provider Hotel IDs

POST

/content/GetProviderContentByProviderHotelIds

Returns the complete raw hotel content from the provider for the specified provider hotel IDs and provider family names.

## Request

Header Params

apikey

string

required

The API key for your account.

Example:

056ec4c3-be6b-4c36-a4cc-a403ce9592a1

accountId

string

required

The account ID of your registered account in Vervotech Mappings.

Example:

DemoAccount

language

string

optional

See [References - Supported Languages](get-provider-content-by-provider-hotel-ids.md)

Example: `en-US`

Default:

en-US

Body Params application/json

ProviderHotelIdentifiers

array [object] (ProviderHotelIdentifiers)

ProviderHotelIdentifiers

optional

Mandatory. Preferred provider information. Maximum 100 Provider Hotel Ids allowed per request.

ProviderHotelId

string

optional

Provider hotel id.

Example:

34536

ProviderFamily

string

optional

Name of hotel provider.

Example:

EAN

Examples

## Responses

🟢200OK

application/json

OK

Bodyapplication/json

Status

boolean (Status)

Status

optional

Boolean value indicating the response status of the API. For example, If the return value is true, it means API call was successful.

Message

string (Message)

Message

optional

A human readable message giving details depending upon type of API type or call status.

Example:

Success

StatusCode

optional

[References - API Status codes](get-provider-content-by-provider-hotel-ids.md)

Example:

2000

Hotels

array [object]

optional

Hotel content

ProviderHotels

array[object (HotelContent)]

optional

List of provider hotels

VervotechId

number

optional

Vervotech Mappings hotel id

Example:

360800

🟠403Forbidden

🟠404Not Found

🔴500Internal Server Error

🔴503Service Unavailable

Request Request Example

Shell

JavaScript

Java

cURLcURL-WindowsHttpiewgetPowerShell

```
curl --location 'https://hotelmapping.vervotech.com/api/3.0/content/GetProviderContentByProviderHotelIds' \
--header 'apikey: [REDACTED]' \
--header 'accountId: DemoAccount' \
--header 'language;' \
--header 'Content-Type: application/json' \
--data '{
    "ProviderHotelIdentifiers": [
        {
            "ProviderHotelId": "34536",
            "ProviderFamily": "EAN"
        }
    ]
}'
```

Response Response Example

200 - Example 1

```
{
    "Status": true,
    "Message": "Success",
    "StatusCode": 2000,
    "Hotels": [
        {
            "ProviderHotels": [
                {
                    "ProviderHotelId": "3434358",
                    "VervotechId": 16042757,
                    "LanguageCode": "en-US",
                    "Name": "Imperial Motel",
                    "ProviderFamily": "EAN",
                    "Rating": 2,
                    "BrandName": "TAJ",
                    "BrandCode": "T123",
                    "ChainCode": "T123",
                    "ChainName": "C123",
                    "MasterPropertyType": "Hotel",
                    "PropertyType": "Hotel",
                    "Facilities": [
                        {
                            "id": "1",
                            "name": "WiFi",
                            "masterFacilityId": "1"
                        }
                    ],
                    "HeroImage": "http://heroimage.png",
                    "ProviderHeroImageHref": "https://heromimae.com",
                    "Rooms": [
                        {
                            "RoomId": "R123",
                            "Type": "Deluxe",
                            "Category": "Suite",
                            "Occupancy": "Triple",
                            "BedroomCount": 2,
                            "Description": "Premium Deluxe",
                            "Facilities": [
                                {
                                    "id": "1",
                                    "name": "WiFi",
                                    "masterFacilityId": "1"
                                }
                            ],
                            "Beds": [
                                {
                                    "type": "King",
                                    "count": 1
                                }
                            ],
                            "MaxGuestAllowed": 0,
                            "MaxAdultAllowed": 0,
                            "MaxChildrenAllowed": 0,
                            "Views": [
                                "string"
                            ],
                            "Area": {
                                "SquareMeters": "600m",
                                "SquareFeet": "850 feet",
                                "Text": ""
                            }
                        }
                    ],
                    "MasterChainName": "Mariott",
                    "PopularityScore": 33,
                    "ContentScore": 12,
                    "LicenseNumber": null,
                    "GeoCode": {
                        "Lat": 25.771112,
                        "Long": -80.27933
                    },
                    "ProviderGeocodes": {
                        "Lat": 25.771112,
                        "Long": -80.27933
                    },
                    "Checkout": {
                        "Time": "09:22:00"
                    },
                    "Descriptions": [
                        {
                            "Type": "amenities",
                            "Text": "Tennis court"
                        }
                    ],
                    "Policies": [
                        {
                            "Text": "no swimming after 8pm",
                            "Title": "swimming time"
                        }
                    ],
                    "Checkin": {
                        "BeginTime": "09:22:00",
                        "EndTime": "10:22:00",
                        "MinAge": 0,
                        "Instructions": [
                            "No breakfast will be provided after check-in time"
                        ],
                        "SpecialInstructions": [
                            null
                        ]
                    },
                    "Attributes": [
                        {
                            "Key": "Smoking",
                            "Desc": "Smoking permission",
                            "Value": "No Smoking"
                        }
                    ],
                    "Statistics": [
                        {
                            "Id": 23,
                            "Name": "Missing Name",
                            "Value": 32
                        }
                    ],
                    "Reviews": [
                        {
                            "Rating": 4,
                            "Count": 21243,
                            "RatingImage": null,
                            "Provider": "TripAdvisor",
                            "CategoryRatings": [
                                {
                                    "Category": "cleanliness",
                                    "Rating": 1.5
                                }
                            ],
                            "GuestReviews": [
                                {
                                    "ReviewerName": "Lara",
                                    "Source": "Expedia",
                                    "Title": "Value for money!",
                                    "Text": "Excellent! It was value for money and staff were always ready to be of assistance, great atmosphere!",
                                    "Rating": "5 star",
                                    "TravelCompanion": "friends,family, pet"
                                }
                            ]
                        }
                    ],
                    "PointOfInterests": [
                        {
                            "Name": "Gateway",
                            "Type": "monument",
                            "Distance": "10km",
                            "Geocode": null,
                            "Unit": "Km"
                        }
                    ],
                    "Fees": [
                        {
                            "Text": "string",
                            "Fees": "39.87",
                            "Frequency": "per night",
                            "Assignment": "per room",
                            "Type": "Mandatory"
                        }
                    ],
                    "Contact": {
                        "Fax": "+1 323 555 1234",
                        "Web": "HotelSeaView.com",
                        "Phones": [
                            "+1 2323-3433-3433"
                        ],
                        "Emails": [
                            "abc@gmail.com"
                        ],
                        "Address": {
                            "Line1": "West Flagler Street Miami, West Flagler Street , CORAL GABLES",
                            "Line2": "NA",
                            "City": "Coral Gables",
                            "Code": "12",
                            "DestinationCode": "ABD",
                            "StateCode": "121",
                            "State": "Florida",
                            "PostalCode": "3880",
                            "Country": "United States of America",
                            "CountryCode": "US"
                        }
                    },
                    "Images": [
                        {
                            "Caption": "sunset",
                            "Category": "sunset",
                            "RoomId": "R2127",
                            "Links": [
                                {
                                    "Href": "string",
                                    "ProviderHref": "http://heroimage.png",
                                    "Size": "Unknown"
                                }
                            ]
                        }
                    ]
                }
            ],
            "VervotechId": 360800
        }
    ]
}
```

[Previous

Get All Provider Names](get-all-provider-names.md)[Next

Get Provider Content by Vervotech IDs](get-provider-content-by-vervotech-ids.md)

## API specification (from OpenAPI)

`POST https://hotelmapping.vervotech.com/api/3.0/content/GetProviderContentByProviderHotelIds`

### Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `apikey` | header | string | yes |  |
| `accountId` | header | string | yes |  |

### Request body (`application/json`)

| Field | Type | Required | Description |
|---|---|---|---|
| `contentFieldPreferences` | array of Unica.Core.Contracts.Models.HotelsAPI.HotelContentField (string), nullable | no |  |
| `providerHotelIdentifiers` | array of Unica.Core.Contracts.Models.ProviderHotelIdentifier (object), nullable | no |  |
| `providerHotelIdentifiers[].providerHotelId` | string, nullable | no |  |
| `providerHotelIdentifiers[].providerFamily` | string, nullable | no |  |
| `isLightWeight` | boolean | no |  |

### Responses

#### 200 OK

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | boolean | no |  |
| `message` | string, nullable | no |  |
| `statusCode` | integer (int32) | no |  |
| `hotels` | array of Unica.Core.Contracts.Models.HotelsAPI.HotelMappingV3.ProviderHotelMappings (object), nullable | no |  |
| `hotels[].providerHotels` | array of Unica.DataContracts.HotelMappingV3.ProviderHotel (object), nullable | no |  |
| `hotels[].providerHotels[].vervotechId` | integer (int32) | no |  |
| `hotels[].providerHotels[].languageCode` | string, nullable | no |  |
| `hotels[].providerHotels[].name` | string, nullable | no |  |
| `hotels[].providerHotels[].providerFamily` | string, nullable | no |  |
| `hotels[].providerHotels[].contact` | Unica.DataContracts.Common.Contact (object) | no |  |
| `hotels[].providerHotels[].contact.address` | Unica.DataContracts.Common.Address (object) | no |  |
| `hotels[].providerHotels[].contact.address.line1` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.line2` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.city` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.code` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.destinationCode` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.state` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.stateCode` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.country` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.countryCode` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.address.postalCode` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.phones` | array of string, nullable | no |  |
| `hotels[].providerHotels[].contact.fax` | string, nullable | no |  |
| `hotels[].providerHotels[].contact.emails` | array of string, nullable | no |  |
| `hotels[].providerHotels[].contact.web` | string, nullable | no |  |
| `hotels[].providerHotels[].rating` | number (float), nullable | no |  |
| `hotels[].providerHotels[].reviews` | array of Unica.DataContracts.Common.UserReview (object), nullable | no |  |
| `hotels[].providerHotels[].reviews[].rating` | number (float) | no |  |
| `hotels[].providerHotels[].reviews[].count` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].reviews[].ratingImage` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].provider` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].categoryRatings` | array of Unica.DataContracts.Common.CategoryRating (object), nullable | no |  |
| `hotels[].providerHotels[].reviews[].categoryRatings[].category` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].categoryRatings[].rating` | number (float) | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews` | array of Unica.DataContracts.Common.GuestReview (object), nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].reviewerName` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].source` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].title` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].text` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].rating` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].travelCompanion` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].category` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].guestReviews[].categoryId` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].reviewsDistribution` | array of Unica.DataContracts.Common.ReviewDistribution (object), nullable | no |  |
| `hotels[].providerHotels[].reviews[].reviewsDistribution[].stars` | string, nullable | no |  |
| `hotels[].providerHotels[].reviews[].reviewsDistribution[].reviewsCount` | string, nullable | no |  |
| `hotels[].providerHotels[].geoCode` | Unica.DataContracts.Common.GeoCode (object) | no |  |
| `hotels[].providerHotels[].geoCode.lat` | number (float) | no |  |
| `hotels[].providerHotels[].geoCode.long` | number (float) | no |  |
| `hotels[].providerHotels[].providerGeocodes` | Unica.DataContracts.Common.GeoCode (object) | no | Fields: same as `Unica.DataContracts.Common.GeoCode` above. |
| `hotels[].providerHotels[].brandName` | string, nullable | no |  |
| `hotels[].providerHotels[].brandCode` | string, nullable | no |  |
| `hotels[].providerHotels[].chainName` | string, nullable | no |  |
| `hotels[].providerHotels[].chainCode` | string, nullable | no |  |
| `hotels[].providerHotels[].masterPropertyType` | string, nullable | no |  |
| `hotels[].providerHotels[].propertyType` | string, nullable | no |  |
| `hotels[].providerHotels[].facilities` | array of Unica.DataContracts.Common.Facility (object), nullable | no |  |
| `hotels[].providerHotels[].facilities[].id` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].facilities[].name` | string, nullable | no |  |
| `hotels[].providerHotels[].facilities[].groupId` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].facilities[].groupName` | string, nullable | no |  |
| `hotels[].providerHotels[].facilities[].isChargeable` | boolean, nullable | no |  |
| `hotels[].providerHotels[].heroImage` | string, nullable | no |  |
| `hotels[].providerHotels[].providerHeroImageHref` | string, nullable | no |  |
| `hotels[].providerHotels[].images` | array of Unica.DataContracts.Common.Image (object), nullable | no |  |
| `hotels[].providerHotels[].images[].caption` | string, nullable | no |  |
| `hotels[].providerHotels[].images[].category` | string, nullable | no |  |
| `hotels[].providerHotels[].images[].links` | array of Unica.DataContracts.Common.Link (object), nullable | no |  |
| `hotels[].providerHotels[].images[].links[].size` | Unica.DataContracts.Common.ImageSize (string) | no | Allowed: `Unknown`, `XS`, `Standard`, `XL`, `XXL` |
| `hotels[].providerHotels[].images[].links[].providerHref` | string, nullable | no |  |
| `hotels[].providerHotels[].images[].links[].href` | string, nullable | no |  |
| `hotels[].providerHotels[].images[].links[].links` | Unica.DataContracts.Common.Link (object) | no | Fields: same as `Unica.DataContracts.Common.Link` above. |
| `hotels[].providerHotels[].images[].roomId` | array of string, nullable | no |  |
| `hotels[].providerHotels[].descriptions` | array of Unica.DataContracts.Common.Description (object), nullable | no |  |
| `hotels[].providerHotels[].descriptions[].type` | string, nullable | no |  |
| `hotels[].providerHotels[].descriptions[].text` | string, nullable | no |  |
| `hotels[].providerHotels[].checkin` | Unica.DataContracts.Common.CheckinInfo (object) | no |  |
| `hotels[].providerHotels[].checkin.beginTime` | string, nullable | no |  |
| `hotels[].providerHotels[].checkin.endTime` | string, nullable | no |  |
| `hotels[].providerHotels[].checkin.instructions` | array of string, nullable | no |  |
| `hotels[].providerHotels[].checkin.specialInstructions` | array of string, nullable | no |  |
| `hotels[].providerHotels[].checkin.minAge` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].checkout` | Unica.DataContracts.Common.CheckoutInfo (object) | no |  |
| `hotels[].providerHotels[].checkout.time` | string, nullable | no |  |
| `hotels[].providerHotels[].fees` | array of Unica.DataContracts.Common.Fee (object), nullable | no |  |
| `hotels[].providerHotels[].fees[].type` | Unica.DataContracts.Common.FeeType (string) | no | Allowed: `Mandatory`, `Optional` |
| `hotels[].providerHotels[].fees[].fees` | string, nullable | no |  |
| `hotels[].providerHotels[].fees[].assignment` | string, nullable | no |  |
| `hotels[].providerHotels[].fees[].frequency` | string, nullable | no |  |
| `hotels[].providerHotels[].fees[].text` | string, nullable | no |  |
| `hotels[].providerHotels[].policies` | array of Unica.DataContracts.Common.Policy (object), nullable | no |  |
| `hotels[].providerHotels[].policies[].title` | string, nullable | no |  |
| `hotels[].providerHotels[].policies[].text` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms` | array of Unica.DataContracts.Common.Room (object), nullable | no |  |
| `hotels[].providerHotels[].rooms[].roomId` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].type` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].description` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].facilities` | array of Unica.DataContracts.Common.Facility (object), nullable | no | Fields: same as `Unica.DataContracts.Common.Facility` above. |
| `hotels[].providerHotels[].rooms[].beds` | array of Unica.DataContracts.Common.Bed (object), nullable | no |  |
| `hotels[].providerHotels[].rooms[].beds[].providerBedId` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].beds[].type` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].beds[].description` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].beds[].size` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].beds[].count` | integer (int32) | no |  |
| `hotels[].providerHotels[].rooms[].area` | Unica.DataContracts.Common.RoomArea (object) | no |  |
| `hotels[].providerHotels[].rooms[].area.squareMeters` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].area.squareFeet` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].area.text` | string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].image` | array of Unica.DataContracts.Common.Image (object), nullable | no | Fields: same as `Unica.DataContracts.Common.Image` above. |
| `hotels[].providerHotels[].rooms[].views` | array of string, nullable | no |  |
| `hotels[].providerHotels[].rooms[].maxGuestAllowed` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].rooms[].maxAdultAllowed` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].rooms[].maxChildrenAllowed` | integer (int32), nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests` | array of Unica.DataContracts.Common.PointOfInterest (object), nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests[].name` | string, nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests[].locationId` | integer (int32) | no |  |
| `hotels[].providerHotels[].pointOfInterests[].type` | string, nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests[].distance` | string, nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests[].geocode` | string, nullable | no |  |
| `hotels[].providerHotels[].pointOfInterests[].unit` | Unica.DataContracts.Common.DistanceUnit (string) | no | Allowed: `Km`, `Miles`, `Meters` |
| `hotels[].providerHotels[].masterChainName` | string, nullable | no |  |
| `hotels[].providerHotels[].popularityScore` | integer (int32) | no |  |
| `hotels[].providerHotels[].contentScore` | integer (int32) | no |  |
| `hotels[].providerHotels[].licenseNumber` | string, nullable | no |  |
| `hotels[].providerHotels[].attributes` | array of Unica.DataContracts.Common.KeyValue (object), nullable | no |  |
| `hotels[].providerHotels[].attributes[].key` | string, nullable | no |  |
| `hotels[].providerHotels[].attributes[].value` | string, nullable | no |  |
| `hotels[].providerHotels[].attributes[].desc` | string, nullable | no |  |
| `hotels[].providerHotels[].statistics` | array of Unica.DataContracts.Common.Statistics (object), nullable | no |  |
| `hotels[].providerHotels[].statistics[].id` | integer (int32) | no |  |
| `hotels[].providerHotels[].statistics[].name` | string, nullable | no |  |
| `hotels[].providerHotels[].statistics[].value` | string, nullable | no |  |
| `hotels[].providerHotels[].isTopProperty` | boolean, nullable | no |  |
| `hotels[].providerHotels[].currency` | string, nullable | no |  |
| `hotels[].providerHotels[].timeZone` | string, nullable | no |  |
| `hotels[].providerHotels[].providerHotelId` | string, nullable | no |  |
| `hotels[].vervotechId` | integer (int32) | no |  |

