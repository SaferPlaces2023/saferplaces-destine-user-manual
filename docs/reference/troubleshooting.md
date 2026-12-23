# Troubleshooting and FAQ

## A step in the chat is shown in red

A step failed, for example a data query or a service call. The assistant reads
the error and normally retries with a corrected approach on its own. If the
conversation stops after a red step, ask: *"What went wrong? Try again."*

## "Cannot cast GEOMETRY with CRS …" or another CRS error

Two layers in the analysis use different coordinate reference systems. Ask the
assistant to reproject one of them (*"reproject the buildings to EPSG:3857"*) or
to work in the CRS of the water-depth layer.

## The job takes a long time or seems stuck

Simulations run as jobs on the cloud. SaferRain and SaferCoast usually return
quickly; UnTRIM 2D, SaferSat and SaferFire are queued on batch machines and can
take several minutes or more for large areas. You can keep working in the
meantime. If nothing changes for a long time, ask the assistant for the job
status.

## The result layer looks empty

- Zoom to the layer: it may cover a different area from your current view.
- Check the legend: very shallow depths may fall below the first colour class.
- For SaferBuildings, the threshold may be too high for the scenario; ask to
  lower it (*"use 10 cm as threshold"*).
- For SaferSat, the area may not have flooded on the dates you gave, or the
  flood may be hidden by vegetation or radar shadow.

## The area is too large

Reduce the area (zoom in or draw a smaller polygon), or use a coarser
resolution for a first screening and refine on the area of interest.

## A download or export does not start

Open the item from the **Artifacts** panel and use its **Download** button. If
your browser blocks pop-ups or downloads from the site, allow them and try
again.

## The Diagnostics counter in the status bar is not zero

**Diagnostics** collects technical messages from the workspace (for example
layers that could not be loaded). Click it to see the list; most messages are
informational and do not affect results.

## Login fails

{{ product }} uses your DestinE account. Check that you can sign in to the
DestinE platform and that {{ product }} is enabled for your account (see
{doc}`../getting-started/access`).

```{todo}
Collect the most frequent issues from beta users and add them here.
```
