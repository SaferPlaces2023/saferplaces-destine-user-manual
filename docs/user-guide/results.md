# Viewing and exporting results

## Viewing results

Every result the assistant produces appears in three places:

- **On the map**, as a new layer with its legend in the **Layer legends**
  panel (for example water depth as a blue ramp, flooded buildings coloured by
  depth class).
- **In the chat**, as a short written summary of the main numbers.
- **In the Artifacts panel**, for reports and data exports.

```{figure} ../_static/img/ui/map-legends.png
:alt: Layer legends
:width: 260px
:align: right

Legends of the result layers: flooded buildings by depth class, water depth
ramp and DEM.
```

```{raw} html
<div style="clear: both"></div>
```

### Working with result layers

| Task | How |
|---|---|
| Show or hide a layer | Checkbox in **Layer legends**, or **Layer Control** on the map |
| Change colours or classes | **Style** panel on the right edge, or ask the assistant (*"use 5 depth classes"*) |
| Compare two scenarios | **View → Split View**, with one scenario on each side |
| See water in 3D | Turn on terrain on the map, or use **SaferPlaces → 3D flood view** |
| Read values on the map | **Identify features** in the layer actions, then click on the map |
| Query a result | Ask in the chat: *"What is the maximum depth in the old town?"* |
| Add review notes | **Comments → Add Comment**, then click on the map |

## Exporting

| What | Format | How |
|---|---|---|
| Raster results (water depth, flood extent, fire front) | GeoTIFF / Cloud-Optimized GeoTIFF | **Download** from the Artifacts or Layers panel, or ask the assistant |
| Vector results (flooded buildings, damage) | GeoJSON | **Download** from the Artifacts panel |
| Analysis data | JSON | Artifact cards tagged `JSON` |
| Reports | HTML | **Download** or **Export as artifact** under the report in the chat |
| The whole project as a web page | HTML | **Project → Export as HTML** |
| Map for printing | Print layout | **Project → Print Layout** |
| Narrative presentation | Story map | **Project → Story Map** |

```{figure} ../_static/img/ui/panel-artifacts.png
:alt: Artifacts panel
:width: 280px
:align: right
```

Each artifact card shows its format, its type (for example *Flooded Buildings
Report*) and the service that produced it, with **Open** and **Download**
buttons.

```{raw} html
<div style="clear: both"></div>
```

```{todo}
Confirm how files are stored on DestinE (download only, or also DestinE
storage) and how long results are retained.
```

## Reproducibility

Every analysis can be traced back to its inputs:

- **The chat keeps the full trail.** Each step the assistant takes is shown in
  the conversation, including the service called, the parameters used and any
  data query (for example `run_sql` statements). Failed steps are shown in red
  together with the retry.
- **Each service run has an ID.** Simulations and analyses are executed as
  jobs on the SaferPlaces processing API, which follows the OGC API – Processes
  standard; each job has an identifier and records its inputs.
- **Projects can be saved and reopened.** Use **Save project** to keep layers,
  styles, artifacts and conversation together, and **Project → Save as
  template** to rerun the same set-up on another area.

To cite a result, record the model, the area, the scenario parameters and the
date of the run, as listed in the chat.

```{todo}
Confirm which metadata (model version, input datasets, parameters) is embedded
in exported files.
```
