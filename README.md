# Scientific Debate Framework

A single-page educational site for applying consistent definitions, evidence and classification to scientific and philosophical claims. Contains seven scientific examples and ten atheist–theist dialogues.

## Site
GitHub Pages (main branch, repository root). No backend, subscriptions, external JavaScript libraries or paid service dependencies.

## Source
The three Markdown documents are the authoritative content. To regenerate `index.html`, install Pandoc and Python 3, then run `python build.py`. The committed HTML is ready to serve without a build.

Open `index.html` locally or serve this directory with `python -m http.server 8000`.
