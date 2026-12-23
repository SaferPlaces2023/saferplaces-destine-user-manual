# Satellite flood mapping (SaferSat)

SaferSat maps **observed** floods from satellite imagery. It compares Sentinel-1
radar (SAR) images taken before and after an event and uses a deep-learning
model to detect the flooded areas. Radar sees through clouds and works at
night, so it can map a flood while the weather is still bad.

Use it to:

- map the real extent of a past or ongoing flood;
- check a simulation against what actually happened;
- feed the observed flood into {doc}`building-level analysis <digital-twin>`.

## Inputs

| Input | Meaning | Default |
|---|---|---|
| Area | Area of interest (bounding box) | Current map view |
| Event date | Date of the flood; separates the "before" and "after" images | — (required) |
| End date | End of the post-event observation window | — (required) |
| Start date | Start of the pre-event baseline | Computed automatically |
| Confidence | Probability threshold of the AI model, or automatic | Automatic |
| Minimum area | Smallest contiguous area kept as flood | 5,000 m² |
| Maximum slope | Steepest terrain where water can pool | 10° |

The assistant usually only needs the area and the dates:
*"Map the flood of 17 May 2023 in this area using Sentinel-1, observing until
22 May."*

### Optional analyses

| Option | What it adds |
|---|---|
| Optical imagery | Post-event Sentinel-2 and Landsat images, for visual checks |
| Blind-spot analysis | Radar shadow and blind-spot layers, where SAR cannot see water |
| Impact analysis | Population exposure and land-use impact statistics |
| Revisit analysis | Forecast of the next satellite passes over the area |

## Outputs

- a **flood map** (flooded / not flooded) for the observation window;
- the optional layers and statistics listed above.

## Interpreting the output

- SAR detects **open water**. Flooding under dense vegetation or between tall
  buildings can be missed; use the blind-spot layer to see where.
- The map shows the flood **at the time of the satellite pass**, not its
  maximum extent.
- Small patches below the minimum area are removed on purpose; lower the
  threshold if you need them.

```{todo}
Confirm geographic coverage and typical processing time on DestinE, the model
offered by default (ResWaveUNet or MambaFlood), and add an example screenshot.
```
