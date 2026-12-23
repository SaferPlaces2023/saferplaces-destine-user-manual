# Capabilities overview

The table lists what {{ product }} can do and the SaferPlaces service the
assistant calls for each capability.

| Capability | Service | What it produces | Status in this release |
|---|---|---|---|
| Pluvial flood hazard mapping (rapid) | SaferRain | Maximum water depth from a rainfall intensity or rainfall map | Available |
| Pluvial and coastal flood simulation (hydrodynamic) | UnTRIM 2D | Water depth in time from rain and/or extreme sea level | TODO |
| Pluvial, coastal and river flood simulation (2D shallow water) | SWClone | Water depth from rain, sea level and river inflows | TODO |
| Coastal flood hazard mapping | SaferCoast | Water depth from an extreme sea level or a return period (historical or SSP5-8.5), with optional barriers | TODO |
| Building-level exposure | SaferBuildings | Flooded buildings, water-depth statistics, summaries by building type | Available |
| Building damage estimation | SaferDamage | Estimated damage per building from a water-depth map | TODO |
| Satellite flood mapping | SaferSat | Flooded areas detected from Sentinel-1 SAR imagery for an area and event date | TODO |
| Wildfire spread simulation | SaferFire | Fire-spread maps from ignition points, wind and fuel moisture | TODO |
| Digital twin of an area | DigitalTwin, Terra-Twin | DEM, buildings, roads, land use, sea mask and thematic layers (hydrology, land cover, soil) | Available |
| Precipitation nowcast/forecast retrieval | SaferCast (DPC, MeteoBlue) | Observed and forecast rainfall for forecast-driven analysis | TODO |
| Climate scenario analysis | DestinE Climate Adaptation DT | Climate-projected inputs for scenarios | TODO |
| Satellite and aerial imagery | Microsoft Planetary Computer | Sentinel-2, Landsat, Copernicus DEM and other collections as map layers | TODO |
| Geoprocessing and spatial SQL | Built-in tools | Vector and raster tools, SQL queries on loaded layers, Model Builder workflows | Available |

*Available* means the capability has been demonstrated end to end through the
assistant in the current workspace.

```{todo}
Fill the remaining status cells (Available / Beta / Planned) for DestinE users.
The services listed are all exposed by the SaferPlaces processing API
(OGC API – Processes); confirm which ones the agent offers in this release.
```

See {doc}`../user-guide/flood-simulation` and
{doc}`../user-guide/digital-twin` and {doc}`../user-guide/satellite`
for details on each service.
