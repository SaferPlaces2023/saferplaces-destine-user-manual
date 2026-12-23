# Your first session

This walkthrough takes you from an empty conversation to your first flood map.

## 1. Open a new conversation

Open {{ product }} and create or open a project. The workspace shows the map
in the centre, the side panels (Artifacts, Browser, Layers) on the left and the
**SaferPlaces AI Assistant** on the right. To start a fresh conversation, use
**Clear conversation** in the assistant header. See
{doc}`../user-guide/workspace-overview` for a tour of the interface.

```{todo}
Add an annotated screenshot.
```

## 2. Describe your area and question

Start by telling the assistant *where* and *what*. For example:

```text
I need a pluvial flood hazard map for the centre of Rimini, Italy,
for a 100-year return period rainfall.
```

```{todo}
Replace with a real example prompt that works on the current release, and
show how the area of interest can be given (place name, drawn polygon,
bounding box, uploaded file).
```

## 3. Review the plan

Before running anything compute-intensive, the assistant summarises what it is
going to do: which model, which input data, which parameters.

```{todo}
Confirm whether the user must explicitly approve the plan, and show an example.
```

## 4. Follow the job

Simulations run as asynchronous jobs. You can keep chatting while they run.

```{todo}
Describe job states as shown to the user and typical run times.
```

## 5. Explore the result

The result is added to the map as a new layer, with its legend in the
**Layer legends** panel, and the assistant writes a short summary in the chat.
From here you can:

- **refine** it: *"repeat with 150 mm/h"*;
- **analyse** it: *"which buildings have more than 30 cm of water?"*;
- **compare** scenarios with **View → Split View**;
- **export** it or create a report (see {doc}`../user-guide/results`).
