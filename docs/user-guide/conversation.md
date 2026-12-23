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

### Example requests

From simple to advanced:

1. *"Show the buildings of the city centre of Toulouse."*
2. *"Run a pluvial flood simulation with 100 mm/h of rain for one hour over
   this area."*
3. *"Which buildings have more than 30 cm of water? Group them by type."*
4. *"Map the flood of 17 May 2023 here using Sentinel-1, and count the
   flooded buildings."*
5. *"Compare the 100-year coastal flood today and under SSP5-8.5, with the
   barrier layer as defences."*
6. *"Create a report with the depth distribution, the most affected buildings
   and the flooded road network."*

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
