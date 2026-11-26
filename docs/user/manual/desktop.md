# The desktop application

The desktop application wraps the reader in a native window with Tauri 2, for macOS, Windows and Linux. It reads the library from a folder on the machine, chosen once in a native folder picker and remembered, and opens a source PDF in the operating system's default application.

## What it needs

- Node.js 24 and `npm install`, as for the browser build.
- The current stable Rust toolchain, 1.77.2 or later, and the platform prerequisites listed by Tauri.

## Run it during development

```sh
npm run tauri:dev
```

Tauri runs `npm run dev` first and opens a window of 1280 by 800 pixels, at least 900 by 600, on the development server at `http://127.0.0.1:5173`.

## Build the packages

```sh
npm run tauri:build
```

Tauri runs `npm run build:desktop` first, which builds the page as static files into `build/` (`OFFICIUM_DESKTOP=1` selects the static adapter), and bundles them. The public build never includes the local library.

| Platform | Packages                                                                                    | Configuration                       |
| -------- | ------------------------------------------------------------------------------------------- | ----------------------------------- |
| macOS    | `.app` and `.dmg`, macOS 10.15 or later                                                     | `src-tauri/tauri.macos.conf.json`   |
| Windows  | NSIS and MSI installers, which install WebView2 through its bootstrapper when it is missing | `src-tauri/tauri.windows.conf.json` |
| Linux    | AppImage, DEB and RPM                                                                       | `src-tauri/tauri.linux.conf.json`   |

### A private build

```sh
npm run tauri:build:private
```

This adds `src-tauri/tauri.private.conf.json`, which bundles the ignored `rituals/` folder as the application resource `rituals/`. Bundled personal files are ordinary application resources and are not encrypted. Do not distribute a personal build.

## How it picks its library

![How the desktop application picks its library](../diagrams/desktop-library-choice.svg)

1. The folder it remembers, from the last folder chosen in the picker that loaded.
2. Otherwise, the bundled `rituals/` of a private build.
3. Otherwise, the screen **Kies uw documentenmap** with the button **Kies documentenmap**, which opens the folder picker.

The **Bibliotheek** button in the header opens the picker again to choose another folder. A chosen folder is remembered only when its documents load. The folder is kept in the application's store file `settings.json`, under the key `ritual-library`.

The chosen folder is the library root: documents are found in it and in every folder below it except folders named `sources` and `assets`, and every `source.file`, image `file` and `answer_image` path is relative to it. [The library manual](library.md) gives the documents it finds and the checks they pass.

## The source link

A source link opens the document's PDF in the operating system's default application for PDF files. The application opens only a file ending in `.pdf` inside the library folder.

## Errors

The message is shown under **De bibliotheek kon niet worden geladen**, with the **Kies documentenmap** button to choose another folder.

| Message                                                           | When                                                                |
| ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| `Geen YAML-documenten gevonden.`                                  | the folder holds no document                                        |
| `the selected ritual library is not a directory`                  | the remembered or chosen path is not a folder                       |
| `library paths must be relative and may not contain dot segments` | a section, image or source path that is absolute or has `.` or `..` |
| `library path leaves the selected directory`                      | a path that leads outside the folder                                |
| the operating system's message for a missing file                 | a missing section file, image or source PDF                         |
| `library file not found: <path>`                                  | an image or source path that names a folder                         |
| `only PNG, JPEG, and WebP library assets can be read`             | an image of another type                                            |
| `source path must refer to a PDF`                                 | a source link to a file that is not a PDF                           |
| the validator's message                                           | a refused document, as [the library manual](library.md) lists       |

## Building in CI

`.github/workflows/desktop-build.yml` builds the packages when it is started by hand or when a tag that starts with `v` is pushed. It builds for Apple Silicon macOS, Intel macOS, Windows x86-64 and Linux x86-64 (on Ubuntu 22.04). Each job runs `npm ci`, `npm test`, `npm run check` and `npm run lint` before it builds, and uploads the packages as the workflow artifact `officium-<target>`.

The workflow signs packages when the corresponding repository secrets exist and otherwise produces unsigned artifacts. [The environment reference](../reference/environment.md) lists the secrets. Signing credentials never belong in the repository; the Windows job writes its signing configuration to `src-tauri/tauri.signing.conf.json`, which Git ignores.

## Example

Build the public application and install it:

```sh
npm run tauri:build
```

On the first launch, choose the repository's `examples/` folder in the picker: the application finds the two fictional documents under `examples/rituals/`, their PDFs under `examples/sources/`, and opens the reader on them. The next launch opens the same folder.

## Check the Rust code

```sh
cargo test --manifest-path src-tauri/Cargo.toml
```

This runs the Rust tests of `src-tauri/src/library.rs`, the check of the desktop application's Rust code: they load standalone and directory documents in manifest order and refuse a path that leaves the library. No npm script and no job of the workflow runs it.
