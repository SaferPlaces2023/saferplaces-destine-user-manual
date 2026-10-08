# saferplaces-destine-user-manual

User manual for SaferPlaces Agent on Destine ecosystem.

Sphinx (MyST Markdown) sources for the user manual of SaferPlaces Agentic AI on Destination Earth.

## Build

```bash
pip install -r requirements.txt
make html       # draft build, shows Todo boxes
make release    # release build, hides Todo boxes
```

Output: `docs/_build/html/index.html`. Graphviz (`dot`) must be installed for the architecture diagram.
