# The documentation of Officium

Each page of the documentation, by kind. [The README](../README.md) is the place to start.

## The manual

- [user/manual/reader.md](user/manual/reader.md): the reader all builds share, its index, its controls and the reading position.
- [user/manual/library.md](user/manual/library.md): the library, which folder each build reads, how documents are found and checked, and every error.
- [user/manual/browser.md](user/manual/browser.md): the browser build, its development server, the built server and its endpoints.
- [user/manual/desktop.md](user/manual/desktop.md): the desktop application, its packages, its library folder and its CI build.
- [user/manual/oculus.md](user/manual/oculus.md): the oculus app, its build, what it reads and keeps through the bridge.

## The reference

- [user/reference/document-format.md](user/reference/document-format.md): every key of a library document, with its type and its allowed values.
- [user/reference/endpoints.md](user/reference/endpoints.md): the four endpoints of the browser build's server.
- [user/reference/npm-scripts.md](user/reference/npm-scripts.md): every npm script of `package.json`.
- [user/reference/text-catalogue.md](user/reference/text-catalogue.md): every key of `config/text.yml`.
- [user/reference/environment.md](user/reference/environment.md): the environment variables and the secrets of the desktop workflow.

## The feature map

- [user/feature-map/README.md](user/feature-map/README.md): each capability, grouped by part, with its status and its test.

## The diagrams

- [user/diagrams/architecture.svg](user/diagrams/architecture.svg): the three builds over the shared view, reader and data code.
- [user/diagrams/document-loading.svg](user/diagrams/document-loading.svg): the path of a library document to the reader.
- [user/diagrams/desktop-library-choice.svg](user/diagrams/desktop-library-choice.svg): the order in which the desktop application picks its library.

## The pages in one file

[user/manual.html](user/manual.html) holds the README and every Markdown page above in one HTML file, a tab per page, for reading offline.

## Rebuilding the generated files

Run each from the repository root, with Python 3.10 or later:

```sh
python3 utils/diagrams.py
python3 utils/manual.py . README.md docs/README.md docs/user/manual/reader.md docs/user/manual/library.md docs/user/manual/browser.md docs/user/manual/desktop.md docs/user/manual/oculus.md docs/user/reference/document-format.md docs/user/reference/endpoints.md docs/user/reference/npm-scripts.md docs/user/reference/text-catalogue.md docs/user/reference/environment.md docs/user/feature-map/README.md
```

`utils/diagrams.py` draws the diagrams with `utils/figures.py` into `docs/user/diagrams/`. `utils/manual.py` writes `docs/user/manual.html`; run it again after a change to any page.
