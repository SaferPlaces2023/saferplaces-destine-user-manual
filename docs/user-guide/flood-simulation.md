# Flood hazard simulation

{{ product }} can simulate pluvial (rainfall-driven) and coastal floods over the
area you are working on. You describe the scenario in natural language; the
assistant prepares the terrain, picks the model, runs the job on the SaferPlaces
cloud and adds the resulting water-depth map to your project.

## Available models

| Model | Hazard | How it works | Typical use |
|---|---|---|---|
| **SaferRain** | Pluvial | Fast raster model that computes water depth from rainfall over a DEM. | Rapid screening of a design storm over a whole town. |
| **UnTRIM 2D** | Pluvial and coastal (combined) | Full 2D hydrodynamic model; simulates how water moves in time from rain and/or an extreme sea level. | Detailed studies where flow paths, timing and sea–rain interaction matter. |
| **SaferCoast** | Coastal | Computes the area flooded by an extreme sea level, optionally behind barriers. | Storm-surge and sea-level-rise scenarios along the coast. |
| **SWClone** | Pluvial, coastal and river | 2D semi-implicit shallow-water model with subgrid; takes rain, sea level and river inflows. Heavier, runs on a dedicated multi-core machine. | High-accuracy runs, and events where river inflows matter. |

```{note}
If you do not name a model, the assistant chooses one from your request: a
"quick" or "screening" question usually goes to SaferRain, a request that
mentions time evolution or combined rain and sea level goes to UnTRIM 2D, and a
pure sea-level question goes to SaferCoast.
```

As an indication, a SaferRain run over a 3 × 3 km area at 5 m resolution takes
under a minute; SWClone and UnTRIM 2D runs take longer and are queued on the
cloud.

```{todo}
Confirm typical resolution and run time for each model on DestinE, and how
river inflows are given to SWClone through the assistant.
```

## Inputs

### Terrain

Every simulation runs on a digital elevation model (DEM) of the area. By default
the assistant first builds a {doc}`digital twin <digital-twin>` of the area,
which provides:

- the DEM (high-resolution LiDAR where available, otherwise a global DEM);
- buildings extruded on top of the DEM, so that water flows around them;
- a **sea mask** (sea = 1, land = 0), needed for coastal scenarios.

You can also use your own DEM (see {doc}`data-access`).

### Pluvial scenarios (SaferRain, UnTRIM 2D)

| Parameter | What it means | Default | How to ask for it |
|---|---|---|---|
| Rainfall | Rain intensity in mm/h, or a rainfall map (GeoTIFF) | — (required) | *"100 mm/h of rain"* |
| Event duration | How long the rain (or sea level) lasts | 1 hour | *"a 3-hour storm"* |
| Simulation length | When the simulation stops | 1 hour | *"simulate 6 hours"* |
| Output interval | How often a water-depth snapshot is saved (UnTRIM 2D) | 10 minutes | *"save a map every 30 minutes"* |
| Manning's n | Surface roughness (UnTRIM 2D) | 0.02 | *"use a roughness of 0.03"* |
| Cell size | Model cell side, in DEM pixels (UnTRIM 2D) | 25 pixels | *"use a finer grid"* |

SaferRain can also account for the sewer network: if a pipeline layer is
available for the area, it first estimates the rain drained by the sewers
(SaferSewage) and floods the terrain only with the remaining *net rain*. Ask
for it explicitly: *"use the sewer network layer"*.

### Coastal scenarios (SaferCoast, UnTRIM 2D)

| Parameter | What it means | Default | How to ask for it |
|---|---|---|---|
| Extreme sea level (ESL) | Water level at sea, in metres | — | *"a sea level of 2 m"* |
| Return period | Alternative to ESL: event frequency, 1–1000 years | — | *"the 100-year sea level"* |
| Climate projection | Used with the return period: `historical` or `SSP5-8.5` | historical | *"under SSP5-8.5"* |
| Barriers | Line file of dikes, walls or other defences | none | *"include the barrier layer"* |
| Attenuation | Proxy for friction and infiltration inland from the shoreline (typical 0.001–0.002) | off | *"apply inland attenuation"* |

For SaferCoast, give either an ESL or a return period; if you give both, the
ESL is used.

```{todo}
List the ESL / return-period data source used by SaferCoast and its coverage.
```

## Running a simulation

1. **Define the area.** Zoom the map to your area, or name it:
   *"Work on the city centre of Toulouse."*
2. **Describe the scenario.**
   *"Run a pluvial flood simulation with 100 mm/h of rain for one hour."*
3. **Review the plan.** The assistant states which model it will use, the area
   and the parameters, including any default it applied. Correct anything
   before it starts: *"Use UnTRIM instead, and simulate 3 hours."*
4. **Follow the job.** Each step (digital twin, simulation) appears in the chat
   as it runs. Longer UnTRIM 2D runs are queued on the cloud and can take
   several minutes.
5. **Explore the result.** The water-depth layer is added to the map with its
   legend. Ask follow-up questions:
   *"How many buildings have more than 30 cm of water?"* — see
   {doc}`digital-twin` for building-level analysis.

```{todo}
Add screenshots for steps 2–5.
```

## Interpreting the output

| Output | Content | Unit |
|---|---|---|
| Maximum water depth | Highest water depth reached in each cell during the event | metres |
| Water-depth snapshots (UnTRIM 2D) | Water depth at each output interval, for animation and timing | metres |
| Flood extent | Cells where water depth is above a threshold | — |

Results are raster maps in GeoTIFF or Cloud-Optimized GeoTIFF (COG) format;
the default depends on the model (UnTRIM 2D and SaferCoast: COG; SaferRain:
GeoTIFF) and you can ask for the other one. On the map they are shown with a continuous
blue ramp (darker = deeper).

When reading the results, keep in mind:

- **Scenarios, not forecasts.** A design storm or sea level shows what *could*
  happen under that event, not what will happen on a given day. For
  forecast-driven analysis see {doc}`forecasting`.
- **Resolution matters.** Narrow streets, underpasses and small channels may
  not be resolved on coarse DEMs.
- **Drainage is simplified.** Sewers are taken into account only when SaferRain
  is run with a pipeline layer, and then only as a reduction of the rain; in
  all other cases shallow depths should be read with care.
- **Defences must be in the data.** Barriers not present in the DEM or in a
  barrier file are not taken into account.

See also {doc}`../reference/limitations`.
