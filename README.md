# Experiments

Web experiments and demos, published at https://exp.reversetuna.com.

This is a place to learn and try things out. Everything here is a static page that runs in the browser. There is no server and no build step. GitHub Pages serves the repo as it is.

## Layout

- `index.html` is the homepage. It lists every entry in `registry.js`.
- `registry.js` holds the site title and the list of experiments.
- `assets/` holds the shared styles, the homepage script and styles, and the font.
- `template/` is a starting page to copy.
- Every other folder is one experiment.

## Adding an Experiment

1. Copy `template/` to a new folder with a short lowercase name, for example `feeder-throughput/`.
2. Build the experiment inside that folder. It must work as a standalone static page. Keep its files inside its own folder and load them with relative paths.
3. Keep the "Back to all" link at the top of the page.
4. Add one entry to `ENTRIES` in `registry.js` so the experiment shows up on the homepage.

## Rules

- No server component, no accounts, no tracking.
- Relative links only, so the site works on the custom domain and on the github.io address.
- Third party libraries are copied into the experiment's folder or loaded from a pinned CDN URL.
