# The document format

A document of the library is one standalone YAML file, or a folder holding a `document.yaml` manifest and its section files under `sections/`. Every key below is checked by `src/lib/data/validate.ts`, and the section paths of a manifest by `src/lib/data/sections.ts`. No key has a default: a key marked optional is left out of the document when it is not given. A key the format does not name is ignored. [The library manual](../manual/library.md) gives the error each check reports.

An identifier is a lowercase ASCII word of letters and digits, with single hyphens between them: `^[a-z0-9]+(?:-[a-z0-9]+)*$`.

## The document

| Key              | Type          | Required | Allowed value                                                                    |
| ---------------- | ------------- | -------- | -------------------------------------------------------------------------------- |
| `schema_version` | integer       | yes      | `1`                                                                              |
| `id`             | identifier    | yes      | unique within the library                                                        |
| `order`          | integer       | yes      | 1 or more, unique within the library; the library position                       |
| `document_type`  | string        | yes      | `ritual` for a role-based script, `catechism` for question-and-answer material   |
| `title`          | string        | yes      | nonempty                                                                         |
| `language`       | string        | yes      | nonempty, such as `en` or `nl`                                                   |
| `source.file`    | string        | yes      | a relative path ending in `.pdf`, with no `.` or `..` segment                    |
| `sections`       | list          | yes      | nonempty: section objects in a standalone file, section-file paths in a manifest |
| `roles`          | list of roles | `ritual` | nonempty, each role `id` unique                                                  |

A section-file path has the form `sections/<name>.yaml`, `<name>` of lowercase ASCII letters, digits and hyphens. The order of the `sections` list is the order the reader shows.

## A role

| Key     | Type       | Required | Allowed value                              |
| ------- | ---------- | -------- | ------------------------------------------ |
| `id`    | identifier | yes      | unique within the document's roles         |
| `label` | string     | yes      | nonempty; the name the role selector shows |

## A section

| Key       | Type            | Required    | Allowed value                                    |
| --------- | --------------- | ----------- | ------------------------------------------------ |
| `id`      | identifier      | yes         | unique within the document                       |
| `title`   | string          | yes         | nonempty                                         |
| `entries` | list of entries | `ritual`    | nonempty, each entry `id` unique in the document |
| `blocks`  | list of blocks  | `catechism` | nonempty, each block `id` unique in the document |

## An entry of a role-based document

| Key       | Type                  | Required                 | Allowed value                              |
| --------- | --------------------- | ------------------------ | ------------------------------------------ |
| `id`      | identifier            | yes                      | unique within the document                 |
| `kind`    | string                | yes                      | `speech`, `action`, `direction` or `text`  |
| `speaker` | identifier            | `speech`                 | a role declared in `roles`                 |
| `roles`   | list of identifiers   | `action`                 | nonempty, unique, each declared in `roles` |
| `text`    | string                | one of `text`, `content` | nonempty                                   |
| `content` | list of content parts | one of `text`, `content` | nonempty, with at least one text part      |
| `source`  | source page           | yes                      | as below                                   |

## A content part

| Key       | Type   | Required | Allowed value                                                                   |
| --------- | ------ | -------- | ------------------------------------------------------------------------------- |
| `type`    | string | yes      | `text` or `image`                                                               |
| `text`    | string | `text`   | nonempty                                                                        |
| `file`    | string | `image`  | a relative `.png`, `.jpg`, `.jpeg` or `.webp` path, with no `.` or `..` segment |
| `alt`     | string | `image`  | nonempty; the image's description                                               |
| `display` | string | `image`  | `inline` in the text flow, or `block` on its own line                           |

## A block of a question-and-answer document

| Key            | Type        | Required                                | Allowed value                                                                   |
| -------------- | ----------- | --------------------------------------- | ------------------------------------------------------------------------------- |
| `id`           | identifier  | yes                                     | unique within the document                                                      |
| `type`         | string      | yes                                     | `text`, `prompt` or `pair`                                                      |
| `text`         | string      | `text`, `prompt`                        | nonempty                                                                        |
| `question`     | string      | `pair`                                  | nonempty                                                                        |
| `answer`       | string      | `pair`: one of `answer`, `answer_image` | nonempty                                                                        |
| `answer_image` | string      | `pair`: one of `answer`, `answer_image` | a relative `.png`, `.jpg`, `.jpeg` or `.webp` path, with no `.` or `..` segment |
| `source`       | source page | yes                                     | as below                                                                        |

## A source page

| Key            | Type    | Required | Allowed value                                    |
| -------------- | ------- | -------- | ------------------------------------------------ |
| `pdf_page`     | integer | yes      | 1 or more; the physical page of the PDF          |
| `printed_page` | string  | no       | nonempty; the page label printed in the document |

## Paths

`source.file`, an image `file` and `answer_image` are relative to the library folder: `rituals/` for a personal document, `examples/` for a fictional one, and the chosen folder in the desktop application. Text keeps its spelling, punctuation and line breaks; a YAML block scalar (`text: |`) keeps a line break.

## Example

A standalone question-and-answer document with one section:

```yaml
schema_version: 1
id: review-questions
order: 20
document_type: catechism
title: Review Questions
language: en
source:
    file: sources/review-questions.pdf
sections:
    - id: review
      title: Review
      blocks:
          - id: first-question
            type: pair
            question: Why is the complete document kept visible?
            answer: Because each contribution depends on its surrounding context.
            source:
                pdf_page: 1
                printed_page: '1'
```
