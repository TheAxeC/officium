# The feature map

Each capability of Officium, grouped by part, with its status and the files that show it.

- `works`: the code holds it and a test covers it;
- `untested`: the code holds all of it and no test covers it;
- `partial`: the code holds part of it, and the entry names the part that is missing;
- `planned`: the documentation names it, and no code holds it.

## The library and its documents

| Capability                                                                             | Status | Code                                                       | Test                                                                                            |
| -------------------------------------------------------------------------------------- | ------ | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Validate a role-based document: roles, speakers, action roles, entry kinds             | works  | `src/lib/data/validate.ts`                                 | `tests/data/validate.test.ts`                                                                   |
| Validate a question-and-answer document: text, prompt and pair blocks, answer or image | works  | `src/lib/data/validate.ts`                                 | `tests/data/validate.test.ts`                                                                   |
| Entries of ordered text and image parts                                                | works  | `src/lib/data/validate.ts`, `src/lib/data/images.ts`       | `tests/data/validate.test.ts`                                                                   |
| Refuse a source or image path that can leave the library                               | works  | `src/lib/data/validate.ts`, `src/lib/server/catalogue.ts`  | `tests/data/validate.test.ts`, `tests/server/catalogue.test.ts`                                 |
| Directory documents: a `document.yaml` manifest with ordered section files             | works  | `src/lib/data/sections.ts`, `src/lib/data/parse.ts`        | `tests/data/sections.test.ts`, `tests/server/catalogue.test.ts`, `tests/oculus/library.test.ts` |
| Order the library by `order`, refuse a duplicate `id` or `order`                       | works  | `src/lib/data/order.ts`                                    | `tests/data/order.test.ts`                                                                      |
| Personal documents in `rituals/` replace the fictional examples                        | works  | `src/lib/server/catalogue.ts`, `src/lib/oculus/library.ts` | `tests/server/catalogue.test.ts`, `tests/oculus/library.test.ts`                                |
| Keep `rituals/` out of Git                                                             | works  | `.gitignore`                                               | `tests/privacy.test.ts`                                                                         |
| Interface strings from `config/text.yml`                                               | works  | `src/lib/data/text.ts`, `config/text.yml`                  | `tests/browser/reader.spec.ts` (asserts the shown labels)                                       |

## The reader

| Capability                                                        | Status | Code                                                                 | Test                                                                    |
| ----------------------------------------------------------------- | ------ | -------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Index the contributions of the selected role, in document order   | works  | `src/lib/reader/contributions.ts`, `src/lib/views/Navigation.svelte` | `tests/reader/contributions.test.ts`, `tests/browser/reader.spec.ts`    |
| Index the questions and prompts of a question-and-answer document | works  | `src/lib/reader/contributions.ts`                                    | `tests/reader/contributions.test.ts`, `tests/browser/reader.spec.ts`    |
| Highlight the selected role's passages in the whole document      | works  | `src/lib/views/RitualDocument.svelte`                                | `tests/browser/reader.spec.ts`, `tests/browser/oculus.spec.ts`          |
| Previous and next through the index                               | works  | `src/lib/views/Reader.svelte`                                        | `tests/browser/reader.spec.ts`                                          |
| Jump to a section                                                 | works  | `src/lib/views/Reader.svelte`                                        | `tests/browser/reader.spec.ts`                                          |
| Scroll the document while the header and the arrows stay in place | works  | `src/lib/views/Reader.svelte`, `src/app.css`                         | `tests/browser/reader.spec.ts`                                          |
| Open and close the index on a narrow screen                       | works  | `src/lib/views/Reader.svelte`, `src/app.css`                         | `tests/browser/reader.spec.ts`                                          |
| Keep the reading position in browser storage                      | works  | `src/lib/reader/state.ts`                                            | `tests/reader/state.test.ts`                                            |
| Restore the reading position on start                             | works  | `src/lib/views/Reader.svelte`                                        | `tests/browser/oculus.spec.ts` (restores the role and the current item) |

## The browser build

| Capability                                       | Status   | Code                                                          | Test                                                                                          |
| ------------------------------------------------ | -------- | ------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Serve the catalogue at `/api/catalogue`          | works    | `src/routes/api/catalogue/+server.ts`                         | `tests/browser/reader.spec.ts`                                                                |
| Serve the source PDF at `/api/source/<document>` | works    | `src/routes/api/source/[document]/+server.ts`                 | `tests/browser/reader.spec.ts`                                                                |
| Serve answer images and entry images             | untested | `src/routes/api/answer-image/`, `src/routes/api/entry-image/` | none: `tests/server/catalogue.test.ts` covers the path lookup, no test requests the endpoints |
| Run as a built Node server with `node build`     | untested | `svelte.config.js`                                            | none                                                                                          |

## The desktop application

| Capability                                                                 | Status   | Code                                                                 | Test                                                              |
| -------------------------------------------------------------------------- | -------- | -------------------------------------------------------------------- | ----------------------------------------------------------------- |
| Find standalone and directory documents in the chosen folder               | works    | `src-tauri/src/library.rs`                                           | the Rust tests of `src-tauri/src/library.rs`, run by `cargo test` |
| Refuse a path that leaves the chosen folder                                | works    | `src-tauri/src/library.rs`                                           | the Rust tests of `src-tauri/src/library.rs`, run by `cargo test` |
| Choose, remember and change the library folder                             | untested | `src/lib/desktop/library.ts`, `src/routes/+page.svelte`              | none                                                              |
| Open a private build's bundled `rituals/`                                  | untested | `src-tauri/src/library.rs`, `src-tauri/tauri.private.conf.json`      | none                                                              |
| Show entry images read from the folder                                     | untested | `src/lib/desktop/library.ts`, `src-tauri/src/library.rs`             | none                                                              |
| Open the source PDF in the default application                             | untested | `src-tauri/src/library.rs`                                           | none                                                              |
| Packages for macOS, Windows and Linux, signed in CI when the secrets exist | untested | `src-tauri/tauri.*.conf.json`, `.github/workflows/desktop-build.yml` | none                                                              |

## The oculus app

| Capability                                                              | Status | Code                                                 | Test                                                           |
| ----------------------------------------------------------------------- | ------ | ---------------------------------------------------- | -------------------------------------------------------------- |
| Build as an oculus root app with no inline script                       | works  | `vite.oculus.config.ts`, `src/oculus/`               | `tests/browser/oculus.spec.ts`                                 |
| Read the root key from the app's address                                | works  | `src/lib/oculus/address.ts`                          | `tests/oculus/address.test.ts`                                 |
| Read the library through the file bridge, with images put into the page | works  | `src/lib/oculus/library.ts`                          | `tests/oculus/library.test.ts`                                 |
| Open the source PDF in the file viewer at its page                      | works  | `src/oculus/App.svelte`, `src/lib/oculus/library.ts` | `tests/browser/oculus.spec.ts`, `tests/oculus/library.test.ts` |
| Keep the reading position per tab through the bridge                    | works  | `src/oculus/App.svelte`                              | `tests/browser/oculus.spec.ts`                                 |
| Follow the oculus theme                                                 | works  | `src/oculus/theme.css`                               | `tests/browser/oculus.spec.ts`                                 |
| Show a refused source, a refused state and an unreadable library        | works  | `src/oculus/App.svelte`                              | `tests/browser/oculus.spec.ts`                                 |

## Publishing

| Capability                                                                                        | Status  | Code | Where it is named                                                  |
| ------------------------------------------------------------------------------------------------- | ------- | ---- | ------------------------------------------------------------------ |
| Show the library on a WordPress site with the Simple Membership plugin, to logged-in members only | planned | none | `README.md`, "Publishing to a WordPress membership site (planned)" |
