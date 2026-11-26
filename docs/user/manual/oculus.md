# The oculus app

Officium runs as an app in the oculus workbench when this folder is a folder of the oculus workspace. The app is the same reader, built as static files that oculus serves; it reads the library through oculus's file bridge, so the library is the one in this folder and there is no library picker.

## Build it

```sh
npm run build:oculus
```

This runs `vite build --config vite.oculus.config.ts`, which writes the app to `.oculus/apps/officium/`, with relative asset paths and no inline script. Git, Prettier and ESLint ignore that folder. Run it again after changing the interface.

The app's manifest is `src/oculus/public/app.yml`, copied into the build:

| Key           | Value                                                           |
| ------------- | --------------------------------------------------------------- |
| `name`        | `officium`                                                      |
| `title`       | `Officium`                                                      |
| `description` | `Reads the documents of the officium library from this folder.` |
| `glyph`       | `page`                                                          |
| `bridge`      | `1`                                                             |

## Open it

Oculus finds the app while it runs and lists it in its view catalogue, and the first open asks for your approval. A changed app asks for approval again, unless it was approved with "Keep approved while I edit".

The app reads its folder's root key from its address, which has the form `/apps/@<root>/<name>/<key>/`, and loads the oculus bridge from `/apps/-/oculus.js`.

## What it reads and keeps

- **The library**: `rituals/` of this folder, and `examples/rituals/` when `rituals/` holds no document, read through the bridge. Each image is read through the bridge and put into the page. [The library manual](library.md) gives the documents it finds and the checks they pass.
- **The source link**: opens the document's PDF in oculus's file viewer, at the PDF page of its entry.
- **The reading position**: kept per oculus tab through the bridge's state, in the form [the reader manual](reader.md) gives. The app writes no file into this folder and uses no browser storage.
- **The colours**: follow the oculus theme, light or dark, whatever the system's colour scheme. `src/oculus/theme.css` maps the tokens oculus sets on the page onto the palette of `src/app.css`.

## Errors

| Shown                                                                                    | When                                                                           |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| `Er zijn geen documenten gevonden in rituals/ of examples/rituals/ van deze map.`        | neither folder holds a document                                                |
| the validator's message, or `<path>: <word>` for a folder or file the bridge cannot read | the library cannot be loaded, under **De bibliotheek kon niet worden geladen** |
| `<address>: expected an address of the form /apps/@<root>/<name>/<key>/`                 | the app is opened at an address that is not a root app's                       |
| `Het bronbestand kon niet worden geopend: <word>`                                        | oculus refuses to open the source PDF, as a notice                             |
| `De leespositie kon niet worden bewaard: <word>`                                         | oculus refuses to keep the reading position, as a notice                       |

A notice stands above the reader with a **Sluiten** button that closes it.

## Example

With this folder in the oculus workspace and no `rituals/` folder, run `npm run build:oculus`, open Officium from the view catalogue and approve it: the tab shows `Demonstratiescript` with the role selector, and a source link opens `examples/sources/demonstration-ritual.pdf` in a file tab at the entry's page.
