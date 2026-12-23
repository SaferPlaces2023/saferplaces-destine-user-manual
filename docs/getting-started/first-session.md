# Your first session

This walkthrough takes you from an empty map to your first flood map and
building-exposure report. It follows a real session over the city centre of
Toulouse (France); you can repeat it on any city.

## 1. Open a new conversation

Open {{ product }} and create a new project (**Project → New**) or open an
existing one. The workspace shows the map in the centre, the side panels
(Artifacts, Browser, Layers) on the left and the **SaferPlaces AI Assistant**
on the right. To start a fresh conversation, use **Clear conversation** in the
assistant header. See {doc}`../user-guide/workspace-overview` for a tour of the
interface.

```{figure} ../_static/img/ui/assistant-skills.png
:alt: The assistant introducing itself and listing its skills
:width: 260px
:align: right

Ask *"present yourself and explain your skills"* to get an overview of what
the assistant can do.
```

If you are not sure where to start, ask the assistant to introduce itself:

```text
present yourself and explain your skills
```

It replies with the list of what it can do — data acquisition, hazard
simulation, impact analysis, geoprocessing, visualisation — and suggests a
first step. The map is empty at this point: the assistant fetches whatever data
it needs once you name an area.

```{raw} html
<div style="clear: both"></div>
```

## 2. Describe your area and question

```{figure} ../_static/img/ui/session-1-digital-twin.png
:alt: The assistant activating the digital twin over Toulouse city centre
:width: 260px
:align: right

Activating the digital twin: the assistant calls the digital-twin service,
then reports the layers it added.
```

Start by telling the assistant **where** you want to work. The first step is
usually to activate the **digital twin** of the area, which provides the
terrain, buildings and roads used by all later analyses:

```text
activate the digital twin in Toulouse with a bbox of 3 km in the city center
```

The assistant:

1. turns "Toulouse city center" into a bounding box (here about 3 × 3 km
   around Place du Capitole);
2. requests the default layers from the digital-twin service: **DEM**,
   **buildings** and **roads**;
3. adds them to the map and zooms to the area.

In this example it added a 5 m DEM, 7,884 road features and 20,091 building
footprints, and suggested what to do next.

You can give the area as a place name, a bounding box, coordinates, a layer in
the project, or by drawing it on the map.

```{raw} html
<div style="clear: both"></div>
```

## 3. Run a simulation

```{figure} ../_static/img/ui/session-2-saferrain.png
:alt: The assistant running a SaferRain simulation of 100 mm of rain
:width: 260px
:align: right

Running SaferRain: the service call, its status messages and the result.
```

Now describe the scenario:

```text
simulate a pluvial event of 100 mm of rain in 1 h with saferrain
```

Each step the assistant takes is shown in the chat as a collapsible block with
its status messages (for example *Running SaferRain waterdepth simulation…*,
*Registering layers…*) and the parameters it sent to the service. You can
expand a block to check exactly what was run.

If you leave out a parameter, the assistant either asks for it or uses the
model default and tells you which one it used. If you do not name a model, it
picks the one that fits the request (see {doc}`../user-guide/flood-simulation`).

```{raw} html
<div style="clear: both"></div>
```

## 4. Follow the job

Simulations run as jobs on the SaferPlaces cloud. Short jobs such as this
SaferRain run finish in under a minute (about 50 seconds here); heavier models
such as SWClone or UnTRIM 2D, satellite processing and wildfire simulations
can take several minutes. You can keep working on the map while a job runs.

When the job is done, the assistant reports the result: here a new layer
*Toulouse pluvial 100mm – Waterdepth*, together with the hydrological
pre-processing computed from the DEM (blue spots, watersheds, pour points,
streams).

```{todo}
Describe how long-running jobs are shown in the chat (queued / running /
completed) once the DestinE deployment is final.
```

## 5. Explore the result

```{figure} ../_static/img/ui/session-3-buildings.png
:alt: Building exposure results summarised by the assistant
:width: 260px
:align: right

Building exposure: the assistant summarises the numbers and describes what it
changed on the map.
```

The water-depth layer appears on the map with its legend. From here, ask
follow-up questions. For example:

```text
identify the buildings with more than 30 cm of water
```

The assistant runs the SaferBuildings analysis, then filters and styles the
result:

- **5,416** of 20,091 buildings have some water (≥ 1 cm);
- **1,934** buildings have more than 30 cm, with depths from 0.31 m to 3.31 m;
- a new layer *Toulouse buildings flooded >30cm* is added, coloured with a
  graduated blue ramp by maximum water depth, and the other buildings are
  dimmed so the affected ones stand out.

The assistant also explains the criterion it used (maximum depth anywhere in
the footprint) and offers alternatives (mean depth, breakdown by building
type).

```{raw} html
<div style="clear: both"></div>
```

## 6. Create a report

```{figure} ../_static/img/ui/session-4-report.png
:alt: The assistant composing a report with Download and Export as artifact buttons
:width: 260px
:align: right

The report: aggregate queries, the report preview with **Download** and
**Export as artifact**, and a written summary.
```

Finally:

```text
create the report
```

The assistant runs a few more aggregate queries (depth classes, building types,
road network) and composes an HTML report with a summary. Below the report you
can **Download** it or **Export as artifact**; reports are also added to the
**Artifacts** panel automatically.

Notice the first query in red: it failed because of a coordinate-system
mismatch, and the assistant carried on with the other queries. Failed steps are
always shown, so you can see what went into the result.

From here you can:

- **refine** the scenario: *"repeat with 150 mm"*;
- **extend** the analysis: *"add the flooded roads"*, *"run a SWClone 2D
  simulation for higher accuracy"*;
- **compare** scenarios with **View → Split View**;
- **view the flood in 3D** with **SaferPlaces → 3D flood view**;
- **export** the results (see {doc}`../user-guide/results`).

```{raw} html
<div style="clear: both"></div>
```
