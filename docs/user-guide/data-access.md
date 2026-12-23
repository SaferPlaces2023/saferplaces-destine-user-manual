# Using DestinE and external data

{{ product }} can draw on DestinE Digital Twins, on external data providers and
on data you load yourself.

## DestinE Digital Twins

| Digital Twin | Typical use in {{ product }} |
|---|---|
| Weather-Induced Extremes DT | High-resolution forecasts of extreme precipitation as simulation input. |
| Climate Change Adaptation DT | Future climate scenarios for long-term risk assessment. |

```{todo}
Confirm which DT variables are used and give an example prompt for each.
```

## External data providers

The assistant fetches the base data it needs (terrain, buildings, land use,
satellite imagery) from open providers, usually while building the
{doc}`digital twin <digital-twin>` of your area. See
{doc}`../reference/data-sources` for the full list.

## Using your own data

You can add your own layers to the project with the **Add Data** menu (see
{doc}`workspace-overview`). Once a layer is in the project, refer to it by name
in the chat and the assistant uses it instead of the default source, for
example:

- *"Use my DEM layer `dem_lidar_1m` for the simulation."*
- *"Count the flooded buildings using the `buildings_cadastre` layer."*
- *"Use the barrier layer as coastal defences."*

### Supported formats

| Family | Formats |
|---|---|
| Files | Vector layers (e.g. Shapefile, GeoPackage, GeoJSON), raster layers (e.g. GeoTIFF), delimited text (CSV), CAD (DXF/DWG), File Geodatabase (GDB), GPX, geotagged photos, encoded polylines, MBTiles, OSM PBF |
| Web services | XYZ, WMS, WMTS, WCS, WFS, CSW catalogue, OGC API – Features, OGC Vector Tiles, ArcGIS, GeoJSON URL, STAC, video, DeckGL layers |
| Cloud formats | GeoParquet, FlatGeobuf, PMTiles, Zarr, NetCDF / HDF |

### What each model accepts

| Your data | Used by | Notes |
|---|---|---|
| DEM / DTM (raster) | All flood models, SaferFire | Replaces the digital-twin terrain. Use a projected CRS in metres. |
| Rainfall map (raster) | SaferRain, UnTRIM 2D | Rain intensity in mm/h; multi-band rasters are supported by SaferRain. |
| Buildings (vector polygons) | SaferBuildings, SaferDamage | Replaces the digital-twin buildings. |
| Sewer pipelines (vector lines) | SaferRain | Enables the net-rain computation. |
| Barriers (vector lines) | SaferCoast | Dikes, walls and other coastal defences. |
| Sea mask (raster) | SaferCoast, UnTRIM 2D | 1 = sea, 0 = land. |

```{tip}
Layers in different coordinate reference systems are reprojected on the fly
for display, but analyses are more reliable when inputs share the same CRS.
If an analysis step reports a CRS error, ask the assistant to reproject the
layer first.
```

```{todo}
Confirm upload size limits and where uploaded files are stored on DestinE.
```
