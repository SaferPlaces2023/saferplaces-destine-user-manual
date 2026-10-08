# System architecture

{{ product }} runs on the DestinE platform and is organised in five layers.

```{graphviz}
:caption: High-level architecture of SaferPlaces Agentic AI on DestinE.
:align: center

digraph arch {
  rankdir=TB; nodesep=0.3; ranksep=0.45; newrank=true;
  node [shape=box, style="rounded,filled", fontname="Roboto", fontsize=10, color="#555555"];
  edge [color="#666666", arrowsize=0.7];

  subgraph cluster_user { label="User"; style="rounded"; color="#BBBBBB"; fontname="Roboto";
    user [label="DestinE user\n(web browser)", fillcolor="#FFFFFF"]; }

  subgraph cluster_agentic { label="SaferPlaces Agentic AI"; style="rounded,filled"; fillcolor="#EEEAFE"; color="#8A7BE0"; fontname="Roboto";
    maf  [label="MultiAgent Frontend", fillcolor="#B8ACFB"];
    auth [label="UserAuth Module", fillcolor="#B8ACFB"];
    mab  [label="MultiAgent Backend", fillcolor="#B8ACFB"];
    orch [label="Orchestrator Module", fillcolor="#B8ACFB"]; }

  subgraph cluster_api { label="Services (Argo Workflow)"; style="rounded,filled"; fillcolor="#FFF1E3"; color="#CC7830"; fontname="Roboto";
    sp [label="SaferPlaces API\nSaferRain · SaferFire\nSaferBuildings · DigitalTwin", fillcolor="#FFB575"];
    sc [label="SaferCast API\nDPC · MeteoBlue retrievers", fillcolor="#FFB575"]; }

  subgraph cluster_destine { label="DestinE Platform"; style="rounded,filled"; fillcolor="#E6F8FF"; color="#2C97BB"; fontname="Roboto";
    iam [label="DestinE IAM", fillcolor="#9CE6FF"];
    rt  [label="Runtime platform", fillcolor="#9CE6FF"];
    dl  [label="Data Lake\nDT Weather Extremes\nDT Climate Adaptation", fillcolor="#9CE6FF"];
    svc [label="DestinE Services", fillcolor="#9CE6FF"]; }

  dp [label="External data providers\nCopernicus CDS · GEE · AWS · Planetary Computer\nDTM LiDAR · ESA Land Use", fillcolor="#81E7DE", color="#259D92"];

  user -> maf; maf -> auth; auth -> iam [dir=both];
  maf -> mab; mab -> auth [dir=both]; mab -> orch [dir=both]; mab -> rt;
  orch -> sp [dir=both]; orch -> sc [dir=both];
  orch -> dl; orch -> svc; orch -> dp;
  // stack layers vertically: services above DestinE / external data
  sp -> dl [style=invis]; sc -> dp [style=invis];
  { rank=same; maf; }
  { rank=same; sp; sc; }
  { rank=same; iam; rt; dl; svc; dp; }
}
```

```{list-table}
:header-rows: 1
:widths: 15 35 50

* - Layer
  - Components
  - Role
* - Interface
  - MultiAgent Frontend
  - Chat and map interface used in the browser.
* - Identity
  - UserAuth Module, DestinE IAM
  - Single sign-on with the DestinE account.
* - Agentic
  - MultiAgent Backend, Orchestrator
  - Interprets requests, plans and coordinates the services.
* - Services
  - SaferPlaces API, SaferCast API
  - Simulations, forecasts and post-processing, executed as Argo workflows.
* - Data
  - DestinE Data Lake, external providers
  - Input data for models and analyses.
```

```{todo}
Check this diagram against the latest version of the architecture
(Miro, "DESTINE ARCHITECTURE SAFERPLACES AGENTIC AI V2").
```
