# Working with the assistant

## How the assistant works

Behind the chat there is an agent that plans your request and carries it out
with **tools**: SaferPlaces services (digital twin, simulations, impact
analyses), map actions (add, style, zoom to layers) and data tools (spatial SQL,
geoprocessing, Python). You do not need to know which tool does what: describe
the outcome you want.

### What the assistant can do

| Area | Examples |
|---|---|
| **Data acquisition** | Activate the digital twin of an area (terrain, buildings, roads, land use, hydrology, vegetation and water indices); fetch climate and weather-extreme data from the Destination Earth digital twins; add satellite and aerial imagery from Microsoft Planetary Computer (Sentinel-2, Landsat, Copernicus DEM, …) and basemaps (OpenStreetMap, OpenTopoMap, CARTO); draw areas of interest or ignition points on the map. |
| **Hazard simulation** | Pluvial flood (uniform or spatially distributed rainfall); coastal flood from an extreme sea level, with optional barriers; SWClone 2D shallow-water model for pluvial, coastal and river events; wildfire spread from ignition points and wind. |
| **Impact and exposure** | Overlay water depth on buildings, roads or power stations to get per-asset statistics (flooded area, maximum depth, grouped summaries). |
| **Geoprocessing** | Vector tools (buffer, clip, dissolve, intersection, union, spatial join, …); raster tools for hydrology and terrain (depression filling, flow accumulation, slope, hillshade, …); spatial SQL on the loaded layers; reusable Model Builder workflows. |
| **Visualisation** | Profile layer contents with interactive dashboards; open a 3D view of the flood; restyle layers; switch basemaps or projection. |
| **Computation** | Data processing in Python, and web search for up-to-date information. |

Ask *"present yourself and explain your skills"* at any time for the current
list.

### Following what the assistant does

Every action appears in the chat as it happens:

- **Service calls** are shown as collapsible blocks named after the service
  (for example `digital-twin`, `safer-rain`, `safer-buildings`), with their
  status messages and the parameters sent.
- **Map and data tools** are shown on one line each, for example `list_layers`,
  `run_sql` (with the SQL query), `zoom_to`, `apply_symbology`,
  `set_layer_opacity`.
- **Failed steps are shown in red** with the error message. The assistant
  usually corrects the step and continues.

Every change the assistant makes to the map can be undone with **Edit → Undo**.

## Assistant settings

```{figure} ../_static/img/ui/assistant-settings.png
:alt: Assistant settings with Communication style and Agent permissions
:width: 260px
:align: right
```

Open **Assistant settings** in the header of the assistant panel to adjust:

**Communication style**

: **Expertise** — *Basic*, *Intermediate* or *Advanced*: how much technical
  language and explanation the assistant uses.

: **Detail** — *Concise*, *Balanced* or *Detailed*: how long the answers are.

**Agent permissions**

: **Run code without asking** — run Python or map JavaScript written by the
  assistant immediately. Turn it off to review and confirm each snippet first.

: **Python network access** — let the Python tool fetch URLs (takes effect when
  the Python runtime next starts).

: **Scripts in HTML replies** — run JavaScript in HTML previews (for
  interactive charts). When off, HTML replies are shown as static pages.

```{raw} html
<div style="clear: both"></div>
```

## Writing effective requests

Good requests state four things:

Area
: A place name, coordinates, a bounding box or a drawn polygon.

Hazard and scenario
: For example pluvial flooding from a 100-year rainfall, or the forecast for
  the next 24 hours.

Time
: Historical event, current conditions, forecast window or future climate
  scenario.

Output
: Map of water depth, affected buildings, summary statistics, a file to download.

If something is missing, the assistant asks before running anything.

### Example requests

From simple to advanced (examples 1–3 and 6 are taken from a real session,
see {doc}`../getting-started/first-session`):

1. *"Activate the digital twin in Toulouse with a bbox of 3 km in the city
   centre."*
2. *"Simulate a pluvial event of 100 mm of rain in 1 h with SaferRain."*
3. *"Identify the buildings with more than 30 cm of water."*
4. *"Map the flood of 17 May 2023 here using Sentinel-1, and count the
   flooded buildings."*
5. *"Compare the 100-year coastal flood today and under SSP5-8.5, with the
   barrier layer as defences."*
6. *"Create the report."*

```{todo}
Test examples 4–6 on the DestinE release and replace them if needed.
```

## Iterating on a result

You can refine a previous result in the same conversation ("now repeat it with
a 200-year return period", "zoom on the industrial area"). The assistant
reuses inputs already prepared where possible.

```{todo}
Confirm what context is kept across turns and across conversations.
```

## What the assistant will not do

The agentic layer is constrained: it only runs validated SaferPlaces and
SaferCast services and does not invent hazard values. When a request falls
outside its capabilities, it says so.

Typical out-of-scope requests:

- hazards or models that are not among the available services (see
  {doc}`../reference/capabilities`);
- legal, insurance or engineering certification of a result;
- personal data about the occupants of buildings;
- actions outside the workspace, such as sending results to third parties.
