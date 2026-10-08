# Flood hazard simulation

## Available models

| Service | Use case |
|---|---|
| SaferRain | Rapid pluvial (rainfall-driven) flood hazard mapping. |

```{todo}
Confirm the models exposed through the agent in this release (e.g. SaferRain,
UNTRIM 2D hydrodynamic model) and add one row per model with scope, typical
resolution and run time.
```

## Inputs

| Input | Default source | Can the user provide it? |
|---|---|---|
| Terrain (DTM) | DTM LiDAR where available, otherwise global DEM | TODO |
| Rainfall | Design storm from return period, or observed/forecast rainfall | TODO |
| Land use | ESA Land Use | TODO |

```{todo}
Verify defaults and fill the third column.
```

## Running a simulation

```{todo}
Step-by-step example with screenshots: request, plan confirmation, job
progress, result.
```

## Interpreting the output

```{todo}
Describe output layers (maximum water depth, extent, velocity if available),
units, legend classes and recommended interpretation caveats.
```
