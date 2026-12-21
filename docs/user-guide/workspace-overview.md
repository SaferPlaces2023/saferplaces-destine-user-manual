# Workspace overview

{{ product }} is a map-based workspace where you combine geospatial data, flood
simulations and an AI assistant in a single project. You ask questions in
natural language; the assistant runs the analyses, adds the results to the map
and produces reports you can download or share.

This page introduces the main areas of the interface and walks through a
typical workflow.

## Interface at a glance

The workspace is divided into six areas:

| Area | Position | What it is for |
|------|----------|----------------|
| **Menu bar** | Top | Project, editing, view, data and settings commands |
| **Side panels** | Left | Artifacts, Browser and Layers |
| **Map** | Centre | Interactive 2D/3D map of your project data |
| **Layer legends** | Right of the map | Symbology of the visible layers |
| **SaferPlaces AI Assistant** | Right | Chat with the AI agent |
| **Status bar** | Bottom | Coordinates, zoom, camera and diagnostics |

## Menu bar

| Menu | Main commands |
|------|---------------|
| **Project** | New, Save, Save As, Save as template, Export as HTML, Print Layout, Offline basemap, Story Map |
| **Edit** | Editing commands for the current project |
| **View** | Zoom In / Zoom Out, Previous / Next View, Reset Orientation, Set View, Split View, Rendering engine, View in Google Maps, View in Google Earth |
| **Add Data** | Load files, web services and cloud formats (see [Adding data](#adding-data)) |
| **Settings** | Workspace preferences |
| **SaferPlaces** | SaferPlaces-specific tools, such as the 3D flood view |

On the right side of the menu bar you will find:

- **Light / Dark mode** toggle
- the **project name**, with buttons to **Rename**, **Save** and **Change project**
- the **Account** menu

```{tip}
Save your project regularly with the **Save project** button next to the project
name. Use **Project → Save as template** to reuse the same setup for a new area
of interest.
```

## Side panels

The vertical bar on the far left switches between three panels. Each panel can
be collapsed, closed, or detached as a movable floating panel.

### Artifacts

Artifacts are the outputs produced during your session: reports, data exports
and HTML pages. Each card shows:

- the artifact **title** and the component that **produced** it (for example
  *SaferBuildings API* or *assistant*);
- **tags** with the format (`JSON`, `HTML`) and the artifact type (for example
  *Flooded Buildings Report*);
- an **Open** button to view it and a **Download** button to save it locally.

### Browser

Browse the data sources available to the project and add them to the map.

### Layers

Manage the layers in the map: visibility, drawing order and styling. The
**Style** panel on the far right edge lets you edit the symbology of the
selected layer.

## Adding data

**Add Data** supports three families of sources.

**Files**

- Vector layer, Raster layer, Delimited text layer
- CAD (DXF/DWG), File Geodatabase (GDB)
- Geotagged photos, GPX, Encoded polyline
- MBTiles, OSM PBF

**Web services**

- XYZ, WMS, WMTS, WCS, WFS
- CSW catalog, OGC API – Features, OGC Vector Tiles
- ArcGIS, GeoJSON, STAC, Video, DeckGL layers

**Cloud formats**

- GeoParquet, FlatGeobuf, PMTiles, Zarr, NetCDF / HDF

```{note}
You can also ask the assistant to load or derive data for you — for example,
"add the buildings of the city centre" or "run a 100 mm pluvial scenario".
```

## Map

The map supports 2D and 3D navigation over satellite and vector basemaps. The
controls on the right edge of the map are:

| Control | Action |
|---------|--------|
| **Enter fullscreen** | Expand the map to the whole screen |
| **Reset Pitch & Bearing** | Return to a north-up, top-down view |
| **Disable / Enable globe** | Switch between globe and flat projection |
| **Toggle terrain** | Show 3D terrain; double-click to set exaggeration |
| **Layer Control** | Quickly toggle layers on and off |
| **Layer legends** | Show or hide the legends panel |

A **scale bar** is shown in the bottom-left corner of the map.

### Layer legends

The legends panel lists the visible layers with their symbology — for example
graduated classes of maximum water depth (`flood_wd_max`), a continuous
water-depth colour ramp, or a DEM elevation ramp from *Low* to *High*. Use the
checkbox next to each layer to show or hide it, and the arrow to expand or
collapse its legend.

## SaferPlaces AI Assistant

The assistant panel is where you interact with the AI agent. Type a request in
the input box at the bottom and press **Enter** to send it (**Shift + Enter**
adds a new line).

The assistant can:

- run flood simulations and exposure analyses through SaferPlaces services;
- query project data, showing each step it takes (for example `run_sql`
  statements) so the analysis is transparent and reproducible;
- style and add result layers to the map;
- compose reports, which you can **Download** or **Export as artifact**.

The panel header provides:

| Button | Action |
|--------|--------|
| **Assistant settings** | Configure the assistant |
| **AI usage** | See AI consumption for the session |
| **Chat history** | Reopen previous conversations |
| **Clear conversation** | Start a new conversation |
| **Minimize / Dock / Close** | Arrange the panel |

```{tip}
Steps that fail are shown in red in the conversation. The assistant normally
reads the error and retries with a corrected approach, so you can follow its
reasoning step by step.
```

## Status bar

The bottom bar shows, from left to right:

- **Coords** — pointer coordinates (click to switch coordinate format, e.g.
  decimal degrees);
- **Zoom** — current zoom level;
- **Eye alt** — camera altitude;
- **Bearing** and **Pitch** — camera orientation;
- **BBox** — bounding box of the current view (min lon, min lat, max lon, max lat);
- **Diagnostics** — number of diagnostic messages; click to inspect them.

## Example workflow: building exposure to a pluvial flood

The following example uses the city centre of Toulouse (France).

1. **Set up the area.** Zoom to the area of interest and add the base layers —
   for example a DEM and the city-centre buildings.
2. **Run the scenario.** Ask the assistant: *"Run a 100 mm pluvial scenario on
   the city centre."* The water-depth layer is added to the map with its legend.
3. **Compute exposure.** Ask: *"Which buildings are flooded by more than
   30 cm?"* The assistant calls the SaferBuildings service and adds a layer of
   flooded buildings, coloured by maximum water depth.
4. **Create the report.** Ask: *"Create the report."* The assistant gathers
   aggregates (depth classes, building types, most affected buildings) and
   composes a report with a summary.
5. **Save and share.** Use **Download** or **Export as artifact** in the chat.
   The report appears in the **Artifacts** panel, where you can open or
   download it at any time.

```{admonition} Example result
In the Toulouse example, the 100 mm/h scenario floods about 20% of a 3 km area,
with 1,934 buildings exposed to more than 30 cm of water.
```

## Next steps

- [Adding data](#adding-data)
- {doc}`conversation`
- {doc}`flood-simulation`
- {doc}`results`
