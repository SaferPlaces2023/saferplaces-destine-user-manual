# Your first session

This walkthrough takes you from an empty conversation to your first flood map.

## 1. Open a new conversation

```{todo}
Describe the interface layout: chat panel, map panel, layer list, job status
area. Add an annotated screenshot.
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

```{todo}
Describe how results appear (map layers, legend, summary text) and what the
user can do next (compare, refine, export).
```
