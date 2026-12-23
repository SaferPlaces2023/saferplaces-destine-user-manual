# Digital twin

A **digital twin** is a ready-to-use geospatial model of your area of interest:
terrain, buildings, land use and the derived layers that simulations and impact
analyses need. {{ product }} builds it for you from open and DestinE data, so
you do not have to collect and align these datasets yourself.

## What you get

{{ product }} uses two digital-twin services.

**Digital Twin (simulation-ready)** prepares the inputs of the flood models:

| Layer | Content | Default source |
|---|---|---|
| DEM | Terrain elevation | Best DEM available for the area |
| Buildings | Building footprints | OpenStreetMap (Overture Maps on request) |
| Land use | Land-cover classes | ESA WorldCover |
| DEM with buildings | DEM with buildings extruded on top, so water flows around them | Derived |
| Sea mask | Sea = 1, land = 0, used by coastal models | Derived |

**Terra-Twin (thematic layers)** generates a broader set of layers, grouped by
category, for analysis and mapping:

| Category | Example layers |
|---|---|
| Elevation | DEM |
| Hydrology | Slope, HAND (height above nearest drainage), TWI (topographic wetness index) |
| Constructions | Buildings, extruded on the DEM (default height 10 m) |
| Land cover | Land-cover classes |
| Soil | Soil properties |

You can ask for all layers or only some of them, for example
*"build a digital twin of Venice with only elevation and hydrology layers at
10 m resolution."*

```{todo}
Confirm the DEM sources used on DestinE (LiDAR coverage, Copernicus DEM 30 m
fallback) and the list of soil and land-cover layers delivered by Terra-Twin.
```

## When it is built

- **Automatically**, before a flood simulation or building analysis, when the
  project does not yet have the required layers for that area.
- **On request**, when you ask for it directly:
  *"Create the digital twin of this area."*

Once built, the layers are stored in your project and reused by later
requests on the same area. Ask the assistant to rebuild them (for example with
a different resolution or building source) when needed.

### Options you can set

| Option | Meaning | Default |
|---|---|---|
| Area | Current map view, a named place, a bounding box or a polygon layer | Current map view |
| Clip to polygon | Crop all layers to the polygon instead of its bounding box | Off |
| Resolution | Pixel size of the raster layers, in metres | Chosen by the service (Terra-Twin: 10 m) |
| Building source | OpenStreetMap or Overture Maps | OpenStreetMap |
| Output format | Cloud-Optimized GeoTIFF or GeoTIFF | Service default |

## Building-level analysis (SaferBuildings)

SaferBuildings crosses a water-depth map (from a {doc}`simulation
<flood-simulation>`, a forecast or a satellite flood map) with building
footprints and tells you which buildings are reached by the water.

**Inputs**

| Input | Meaning | Default |
|---|---|---|
| Water depth | A water-depth raster in the project | — (required) |
| Buildings | Buildings layer of the digital twin, or a data provider | Digital twin buildings |
| Threshold | Water depth above which a building counts as flooded | 0.5 m |
| Flood mode | Look for water around the building (`buffer`), inside its footprint (`in-area`) or both (`all`) | buffer |

Building providers currently include Overture Maps and regional services for
Emilia-Romagna and Venice (including Venice critical sites).

**Outputs**

- a **flooded-buildings layer**, styled on the map by maximum water depth;
- optional **water-depth statistics** per building (maximum, mean);
- an optional **summary** by building type and class (for example houses,
  apartments, schools, retail), which the assistant uses to compose reports.

Example requests:

- *"Which buildings have more than 30 cm of water?"*
- *"Give me the number of flooded buildings by type."*
- *"Create a report of the exposed buildings."*

Results can be downloaded as GeoJSON or exported as a report (see
{doc}`results`).

```{todo}
Confirm which building providers are available to DestinE users outside Italy
and list the optional additional operations (add_ops) exposed through the agent.
```

## Wildfire (SaferFire)

SaferFire simulates how a wildfire spreads from one or more ignition points
over the terrain, given wind and fuel-moisture conditions. The output is a set
of fire-spread maps showing the burnt area over time.

Example request:
*"Simulate a fire starting here, with a 30 km/h north-westerly wind."*

```{todo}
Confirm whether SaferFire is exposed to DestinE users in this release (status
Beta?). If yes, document inputs (ignition points, wind speed and direction,
fuel moisture, simulation duration) and output layers; if not, remove this
section.
```
