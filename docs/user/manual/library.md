# The library

The library is the set of YAML documents Officium reads, with their source PDFs and their images. Each build reads it, validates every document with the same validator in `src/lib/data/`, and shows the documents in the reader. A document is written in the format of [the document format reference](../reference/document-format.md).

![How a library document reaches the reader](../diagrams/document-loading.svg)

## Which library a build reads

- **The browser build and the oculus app** read the personal library `rituals/` at the repository root, and the fictional library `examples/rituals/` when `rituals/` holds no document. The paths in `source.file`, `file` and `answer_image` are relative to `rituals/` for a personal document and to `examples/` for a fictional one, so `sources/demonstration-ritual.pdf` in an example is `examples/sources/demonstration-ritual.pdf`.
- **The desktop application** reads the folder it remembers, the `rituals/` folder a private build bundles, or the folder chosen in its picker, in that order. The paths are relative to that folder. See [the desktop manual](desktop.md).

`rituals/` is ignored by Git, and the privacy test fails when Git tracks a path below it. Put personal documents there only; the examples under `examples/` are fictional.

## How a build finds the documents

A build searches the library folder and each folder below it:

- a folder that holds `document.yaml` is one directory document: `document.yaml` is its manifest, its `sections` list names its section files, and nothing else in that folder is read as a document;
- in any other folder, each `.yaml` or `.yml` file is one standalone document.

The browser build and the oculus app skip a symbolic link among these files. The desktop application does not search folders named `sources` or `assets`.

The documents are then ordered by their `order`, and by their title where two orders are equal; two documents with the same `order` are refused, as below.

## How a document is checked

1. The YAML is parsed. A file that does not parse is refused with `invalid YAML: <the parser's message>`.
2. The document is validated against the format: every required key, every allowed value, every identifier unique where the format says so, and every `speaker` and action role declared in `roles`.
3. Each section path of a directory document exists. In the browser build and the oculus app it has the form `sections/<name>.yaml` and stays inside the folder's `sections/` folder; the desktop application refuses a path that is absolute, has `.` or `..` segments or leaves the library folder.
4. Each image exists inside the library folder. The browser build and the oculus app also require the source PDF to exist, and the browser build requires both to lie inside the library folder once symbolic links are followed. The desktop application looks for the source PDF only when its source link is used.
5. The documents of the library have unique `id` values and unique `order` values.

## Errors

The validator's message names the document's path, the field and what was expected:

```text
rituals/training-session/document.yaml: sections[1].entries[3].speaker: unknown role 'guide'
```

The field is written as a path into the document, such as `source.file`, `roles[0].id` or `sections[0].blocks[2].answer_image`, and `$` for the document as a whole. The messages are:

| Message                                                              | When                                                                         |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `expected an object`, `expected an array`                            | a value of the wrong shape                                                   |
| `expected a nonempty string`                                         | a missing or empty text                                                      |
| `expected 1`                                                         | a `schema_version` other than `1`                                            |
| `expected a positive integer`                                        | an `order` or a `pdf_page` below 1 or not a whole number                     |
| `expected a lowercase ASCII identifier`                              | an `id` with capitals, other characters or a double hyphen                   |
| `expected 'ritual' or 'catechism'`                                   | another `document_type`                                                      |
| `expected speech, action, direction, or text`                        | another entry `kind`                                                         |
| `expected text, prompt, or pair`                                     | another block `type`                                                         |
| `expected exactly one of text or content`                            | an entry with both or neither                                                |
| `expected exactly one of answer or answer_image`                     | a pair with both or neither                                                  |
| `expected 'text' or 'image'`, `expected 'inline' or 'block'`         | a content part of another type or display                                    |
| `expected at least one text part`                                    | a `content` list of images only                                              |
| `must not be empty`                                                  | an empty `roles`, `sections`, `entries`, `blocks`, `content` or action roles |
| `duplicate identifier '<id>'`                                        | an `id` used twice where it must be unique                                   |
| `unknown role '<id>'`                                                | a `speaker` or action role not declared in `roles`                           |
| `expected a relative PDF path without dot segments`                  | a `source.file` that is absolute, has `.` or `..`, or is not `.pdf`          |
| `expected a relative PNG, JPEG, or WebP path without dot segments`   | such an image path                                                           |
| `expected a path shaped like 'sections/opening.yaml'`                | a section path of another form                                               |
| `path escapes the sections directory`, `file does not exist: <path>` | a section file outside `sections/`, or missing                               |

A missing source PDF or image is reported as `<document path>: <field>: file does not exist: <path>`, and two documents with one `id` or one `order` as `duplicate document identifier '<id>'` or `duplicate document order '<n>'`.

One refused document stops the whole library from loading; no document is shown until it is corrected. Where the message appears depends on the build:

- **The browser build** logs the message in the terminal of the server process, `npm run dev` or `node build`, and the page shows **De bibliotheek kon niet worden geladen** with `HTTP <status>`.
- **The desktop application** and **the oculus app** show the message itself under **De bibliotheek kon niet worden geladen**.

## Example

A directory document, as `examples/rituals/` and the README's "YAML structure" show it:

```text
rituals/
    sources/
        training-session.pdf
    training-session/
        document.yaml
        sections/
            opening.yaml
            closing.yaml
```

`document.yaml` lists `sections/opening.yaml` and `sections/closing.yaml` in the order the reader shows them, and `source.file: sources/training-session.pdf`, which is relative to `rituals/`.
