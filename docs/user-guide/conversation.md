# Working with the assistant

## How the assistant works

Behind the chat there is a multi-agent system. An **Orchestrator** breaks your
request into steps and calls the appropriate services; specialised agents
handle data retrieval, simulation and post-processing. You do not need to know
which service does what: describe the outcome you want.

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

```{todo}
Add 4–6 tested example prompts, from simple to advanced.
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

```{todo}
List the main out-of-scope request types.
```
