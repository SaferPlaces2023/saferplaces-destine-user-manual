# Workspace overview

{{ product }} is a map-based workspace where you combine geospatial data, flood
simulations and an AI assistant in a single project. You ask questions in
natural language; the assistant runs the analyses, adds the results to the map
and produces reports you can download or share.

This page introduces the main areas of the interface and walks through a
typical workflow.

## Interface at a glance

```{figure} ../_static/img/ui/workspace-overview.jpg
:alt: The SaferPlaces Agentic AI workspace with the Artifacts panel, the map of Toulouse with a pluvial flood, the layer legends and the AI assistant
:width: 100%

The workspace during a pluvial flood analysis of Toulouse city centre: Artifacts
panel (left), map with water depth and flooded buildings (centre), layer legends
and AI assistant (right).
```

The workspace is divided into these areas:

| Area | Position | What it is for |
|------|----------|----------------|
| **Menu bar** | Top | Project, editing, view, data and settings commands |
| **Side panels** | Left | Artifacts, Browser and Layers |
| **Map** | Centre | Interactive 2D/3D map of your project data |
| **Layer legends** | Right of the map | Symbology of the visible layers |
| **SaferPlaces AI Assistant** | Right | Chat with the AI agent |
| **Comments and Style** | Far right edge | Review notes and layer styling |
| **Status bar** | Bottom | Coordinates, zoom, camera and diagnostics |

## Menu bar

````{list-table}
:widths: 50 50
:class: borderless

* - ```{figure} ../_static/img/ui/menu-project.png
    :alt: Project menu
    :width: 240px

    **Project**
    ```
  - ```{figure} ../_static/img/ui/menu-edit.png
    :alt: Edit menu
    :width: 240px

    **Edit**
    ```
* - ```{figure} ../_static/img/ui/menu-view.png
    :alt: View menu
    :width: 240px

    **View**
    ```
  - ```{figure} ../_static/img/ui/menu-settings.png
    :alt: Settings menu
    :width: 220px

    **Settings**
    ```
````

| Menu | Commands |
|------|----------|
| **Project** | New, Save, Save As, Save as template, Export as HTML, Print Layout, Offline Basemap, Story Map |
| **Edit** | Undo / Redo, Select by Expression, Select by Location, Zoom to Selection, Invert Selection, Clear Selection, Export Selected Features as Layer |
| **View** | Zoom In / Zoom Out, Previous / Next View, Reset Orientation, Set View, Split View, Rendering engine, View in Google Maps, View in Google Earth |
| **Add Data** | Load files, web services and cloud formats (see [Adding data](#adding-data)) |
| **Settings** | Language, Layout, Appearance, Interface, Geocoding, AI Providers, Environment Variables, Startup Settings |
| **SaferPlaces** | **3D flood view**: interactive 3D view of the flood water depth over the terrain |

On the right side of the menu bar you will find:

- the **Light / Dark mode** toggle;
- the **project name**, with buttons to **Rename project**, **Save project** and
  **Change project**;
- the **Account** menu.

```{tip}
Save your project regularly with the **Save project** button next to the project
name. Use **Project → Save as template** to reuse the same setup for a new area
of interest. Every change the assistant makes can be undone with **Edit → Undo**
(Ctrl/Cmd + Z).
```

## Side panels

The vertical bar on the far left switches between three panels: **Artifacts**,
**Browser** and **Layers**. Each panel can be collapsed, closed, or detached as
a movable floating panel.

### Artifacts

```{figure} ../_static/img/ui/panel-artifacts.png
:alt: Artifacts panel with two Flooded Buildings Reports and an assistant HTML page
:width: 260px
:align: right
```

Artifacts are the outputs produced during your session: reports, data exports
and HTML pages. Each card shows:

- the artifact **title** and the component that **produced** it (for example
  *SaferBuildings API* or *assistant*);
- **tags** with the format (`JSON`, `HTML`) and the artifact type (for example
  *Flooded Buildings Report*);
- an **Open** button, which shows the artifact in a preview window, and a
  **Download** button to save it locally.

```{raw} html
<div style="clear: both"></div>
```

### Browser

```{figure} ../_static/img/ui/panel-browser.png
:alt: Browser panel with My Data, Services, Recent and Databases
:width: 260px
:align: right
```

The Browser lists the data sources available to the project, with a search box
at the top:

- **My Data** — layers you saved, with buttons to **Import saved layers** and
  **Export saved layers**;
- **Services** — preconfigured connections to XYZ, WMS, WFS, WMTS and ArcGIS
  services; the **+** button next to each type adds a new connection;
- **Recent** — recently used sources;
- **Databases** — database connections (**New database connection**).

Expand a source and add its layers to the map.

```{raw} html
<div style="clear: both"></div>
```

### Layers

```{figure} ../_static/img/ui/panel-layers.png
:alt: Layers panel with the Toulouse layers and their type badges
:width: 260px
:align: right
```

The Layers panel lists the layers of the project, top to bottom in drawing
order. Each row shows a visibility toggle (eye icon), a type badge (for example
`WD` water depth, `BLD` buildings, `RDS` roads, `DEM` terrain, `FLD-BLD`
flooded buildings), the layer name and its format (`VECTOR`, `COG`). Drag a row
by its handle to change the drawing order. The **Background** row sets the
basemap and its opacity.

The toolbar at the top of the panel provides **Celestial body**, **Basemaps**,
**GeoEditor** (draw and edit features), **New group**, **Show all layers**,
**Identify visible layers**, **Layer organization** and **Collapse layers**. A
search box at the bottom of the panel finds layers, places, coordinates or H3
cells.

```{raw} html
<div style="clear: both"></div>
```

```{figure} ../_static/img/ui/panel-layers-actions.png
:alt: Layer actions expanded for the flooded buildings layer
:width: 260px
:align: right
```

Click the **⋯** button on a row to expand its actions:

- an **Opacity** slider;
- **Move up** / **Move down**;
- **Zoom to layer**;
- **Identify features** (click on the map to read attribute values);
- **Open Style panel**;
- **Layer actions** and **Metadata**;
- **Remove layer**.

```{raw} html
<div style="clear: both"></div>
```

## Style and Comments panels

The narrow bar on the far right edge opens two more panels.

```{figure} ../_static/img/ui/panel-style.png
:alt: Style panel for the flooded buildings layer, with a graduated Blues colormap on flood_wd_max
:width: 240px
:align: right
```

**Style** edits the symbology of the selected layer:

- **Insert below** — where the layer sits in the drawing order;
- **Min zoom / Max zoom** — zoom range where the layer is visible;
- **Blend** — blending mode with the layers below;
- **Visualization** — **2D**, or **3D extrusion** for polygons such as buildings;
- **Style type** (for example *Graduated*), **Attribute**, number of
  **Classes**, classification **Scheme** (for example *Equal interval*) and
  **Colormap**;
- **Stops** — the class breaks and their colours, editable one by one;
- **Apply style type**, then outline colour and other options further down.

You can also ask the assistant to restyle a layer, for example *"use 5 classes
from 0.3 to 3 m with a blue ramp"*.

```{raw} html
<div style="clear: both"></div>
```

```{figure} ../_static/img/ui/panel-comments.png
:alt: Comments panel with no open comments
:width: 260px
:align: right
```

**Comments** collects review notes on the map. Click **Add Comment** (shortcut
**C**), then select a location or a feature on the map to drop a note. Filter
comments as **Open**, **Resolved** or **All**. Set your name with the pencil
icon; otherwise comments are shown as *Author*.

```{raw} html
<div style="clear: both"></div>
```

## Adding data

```{figure} ../_static/img/ui/menu-add-data.png
:alt: Add Data menu with Files, Web services and Cloud formats
:width: 160px
:align: right
```

**Add Data** supports three families of sources, plus 3D layers.

**Files**

- Vector layer, Raster layer, Delimited text layer
- CAD (DXF/DWG), File Geodatabase (GDB)
- Geotagged photos, GPX, Encoded polyline
- MBTiles, OSM PBF

**Web services**

- XYZ, WCS, WMS, WMTS, WFS
- CSW catalog, OGC API – Features, OGC Vector Tiles
- ArcGIS, GeoRSS, STAC, Video, Deck.gl layers

**Cloud formats**

- GeoParquet, FlatGeobuf, PMTiles, Zarr, NetCDF / HDF

```{note}
You can also ask the assistant to load or derive data for you — for example,
"activate the digital twin of the city centre" or "add Sentinel-2 imagery of
this area". See {doc}`data-access`.
```

```{raw} html
<div style="clear: both"></div>
```

## Map

```{figure} ../_static/img/ui/map-controls.png
:alt: Map controls
:width: 40px
:align: right
```

The map supports 2D and 3D navigation over satellite and vector basemaps. The
controls on the right edge of the map are, from top to bottom:

| Control | Action |
|---------|--------|
| **Enter fullscreen** | Expand the map to the whole screen |
| **Reset Pitch & Bearing** | Return to a north-up, top-down view (compass) |
| **Disable / Enable globe** | Switch between globe and flat projection |
| **Toggle terrain** | Show 3D terrain; double-click to set exaggeration |
| **Layer Control** | Quickly toggle layers on and off |
| **Layer legends** | Show or hide the legends panel |

A **scale bar** is shown in the bottom-left corner of the map.

### Layer legends

```{figure} ../_static/img/ui/map-legends.png
:alt: Layer legends panel with flooded buildings classes, water depth ramp and DEM ramp
:width: 260px
:align: right
```

The legends panel lists the layers with their symbology — for example graduated
classes of maximum water depth (`flood_wd_max`, in metres), a continuous
water-depth colour ramp (0–3 m), or a DEM elevation ramp from *Low* to *High*.
Use the checkbox next to each layer to show or hide it, and the arrow to expand
or collapse its legend.

```{raw} html
<div style="clear: both"></div>
```

## SaferPlaces AI Assistant

The assistant panel is where you interact with the AI agent. Type a request in
the input box at the bottom and press **Enter** to send it (**Shift + Enter**
adds a new line). How the assistant works and how to write good requests is
described in {doc}`conversation`.

The panel header provides:

| Button | Action |
|--------|--------|
| **Assistant settings** | Communication style and agent permissions (see {doc}`conversation`) |
| **AI usage** | Usage of chats, prompts and tokens against your limits |
| **Chat history** | Reopen previous conversations |
| **Clear conversation** | Start a new conversation |
| **Minimize / Dock / Close** | Arrange the panel |

```{figure} ../_static/img/ui/assistant-usage.png
:alt: AI usage view showing Limits available, chats, prompts and tokens
:width: 260px

**AI usage**: a green indicator shows that all limits are respected, with the
number of chats, prompts and tokens used. Values are estimated from API
counters.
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

The following example uses the city centre of Toulouse (France). It is shown
step by step, with screenshots, in {doc}`../getting-started/first-session`.

1. **Activate the digital twin.** *"Activate the digital twin in Toulouse with a
   bbox of 3 km in the city centre."* The DEM, buildings and roads are added to
   the map.
2. **Run the scenario.** *"Simulate a pluvial event of 100 mm of rain in 1 h
   with SaferRain."* The water-depth layer is added to the map with its legend.
3. **Compute exposure.** *"Identify the buildings with more than 30 cm of
   water."* The assistant calls SaferBuildings and adds a layer of flooded
   buildings, coloured by maximum water depth.
4. **Create the report.** *"Create the report."* The assistant gathers
   aggregates (depth classes, building types, most affected buildings) and
   composes a report with a summary.
5. **Save and share.** Use **Download** or **Export as artifact** in the chat.
   The report appears in the **Artifacts** panel, where you can open or
   download it at any time.

```{admonition} Example result
In the Toulouse example, the 100 mm/h scenario floods about 20% of a 3 km area:
5,416 of 20,091 buildings get some water, and 1,934 face more than 30 cm.
```

## Next steps

- {doc}`conversation`
- {doc}`flood-simulation`
- {doc}`results`
