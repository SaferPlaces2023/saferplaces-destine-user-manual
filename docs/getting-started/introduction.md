# Introduction

## What {{ product }} does

{{ product }} combines a large-language-model assistant with SaferPlaces'
physics-based flood models, nowcasting services and Earth Observation data.
You describe what you need ("simulate a 100-year rainfall event over this
area", "what is the flood forecast for the next 24 hours here?"), and the
assistant:

1. interprets the request and asks for any missing parameters;
2. plans the sequence of services needed to answer it;
3. retrieves the input data and runs the simulations on DestinE infrastructure;
4. returns the results as maps, layers and a written explanation.

```{figure} ../_static/img/ui/workspace-overview.jpg
:alt: The SaferPlaces Agentic AI workspace
:width: 100%

The {{ product }} workspace: map, layers, results and the AI assistant in one
place.
```

```{todo}
Add a one-paragraph description in Stefano's words of the product's value for
DestinE users.
```

## Who this manual is for

This manual assumes you:

- have (or can request) a DestinE platform account;
- are familiar with basic flood-risk concepts (return period, hazard map,
  water depth);
- do not need programming skills: everything described here is done through
  the conversational interface.

## How to read this manual

{doc}`access` and {doc}`first-session` take you from login to your first result.
The **User guide** covers each type of analysis in detail. The **Reference**
section describes architecture, data sources and known limitations.

## Authors

This manual is written and maintained by
[Stefano Bagli](https://github.com/stebubu) and
[Francesca Renzi](https://github.com/FRANRENZI) (GECOsistema S.r.l.).
Sources are on GitHub at
[SaferPlaces2023/saferplaces-destine-user-manual](https://github.com/SaferPlaces2023/saferplaces-destine-user-manual).
