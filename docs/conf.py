# Sphinx configuration — SaferPlaces Agentic AI User Manual (DestinE)
import os

project = "SaferPlaces Agentic AI"
author = "GECOsistema S.r.l."
copyright = "2026, GECOsistema S.r.l."
release = "0.1-draft"
version = release

extensions = [
    "myst_parser",
    "sphinx.ext.todo",
    "sphinx.ext.graphviz",
    "sphinx_copybutton",
]

myst_enable_extensions = ["substitution", "colon_fence", "deflist"]
myst_heading_anchors = 3
myst_substitutions = {
    "product": "SaferPlaces Agentic AI",
    "platform": "Destination Earth (DestinE)",
    "release": release,
}

source_suffix = {".md": "markdown"}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# Draft builds show orange Todo boxes; set DOCS_RELEASE=1 to hide them.
todo_include_todos = os.environ.get("DOCS_RELEASE") != "1"
todo_link_only = True  # avoid leaking local absolute paths in the todolist

numfig = True
graphviz_output_format = "svg"

html_theme = "sphinx_rtd_theme"
html_title = "SaferPlaces Agentic AI — User Manual"
html_short_title = "SaferPlaces Agentic AI"
html_static_path = ["_static"]
html_css_files = ["service-doc.css"]
html_logo = "_static/img/saferplaces-logo-white.svg"
html_theme_options = {"logo_only": False}
