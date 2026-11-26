# The endpoints

The browser build's server answers four `GET` endpoints, each under `src/routes/api/`. Each request loads and validates the library again from the folder the server was started in, as [the library manual](../manual/library.md) gives. A library that cannot be loaded makes each endpoint fail, and the validator's message is logged in the server's terminal.

| Endpoint                                     | Defined in                                                        | Answer                                                                                         |
| -------------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `/api/catalogue`                             | `src/routes/api/catalogue/+server.ts`                             | JSON: the list of the library's validated documents, in library order                          |
| `/api/source/<document>`                     | `src/routes/api/source/[document]/+server.ts`                     | the source PDF of the document with that `id`                                                  |
| `/api/answer-image/<document>/<block>`       | `src/routes/api/answer-image/[document]/[block]/+server.ts`       | the `answer_image` of the pair with that `id`                                                  |
| `/api/entry-image/<document>/<entry>/<part>` | `src/routes/api/entry-image/[document]/[entry]/[part]/+server.ts` | the image at index `<part>`, counted from 0, of the `content` list of the entry with that `id` |

## Headers

| Endpoint                                        | `content-type`                                                     | Other headers                                                                                |
| ----------------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `/api/catalogue`                                | `application/json`                                                 |                                                                                              |
| `/api/source/...`                               | `application/pdf`                                                  | `content-disposition: inline; filename="<document>.pdf"`, `cache-control: private, no-store` |
| `/api/answer-image/...`, `/api/entry-image/...` | `image/png`, `image/jpeg` or `image/webp`, by the file's extension | `cache-control: private, no-store`                                                           |

## The catalogue's JSON

Each document of the list has the keys of the document format written in camel case: `schemaVersion`, `id`, `order`, `documentType`, `title`, `language`, `source` with `file`, `roles`, and `sections`. A section has `id`, `title` and `entries` or `blocks`. An entry has `id`, `kind`, `text`, `content`, `source`, and `speaker` or `roles`; its `text` is the text of its text parts joined by spaces. A block has `id`, `kind` (the format's `type`), `source`, and `text`, or `question` with `answer` or `answerImage`. A source page has `pdfPage` and `printedPage`. The types are in `src/lib/data/model.ts`.

## Errors

| Endpoint                | Status and text                     | When                                                                                      |
| ----------------------- | ----------------------------------- | ----------------------------------------------------------------------------------------- |
| `/api/source/...`       | `404`, `Bronbestand niet gevonden.` | no document has that `id`                                                                 |
| `/api/answer-image/...` | `404`, `Afbeelding niet gevonden.`  | no such document, or no pair with that `id` and an `answer_image`                         |
| `/api/entry-image/...`  | `404`, `Afbeelding niet gevonden.`  | no such document or entry, no image at that index, or an index that is not a whole number |

## Example

```sh
curl -s http://127.0.0.1:5173/api/catalogue
curl -sI http://127.0.0.1:5173/api/source/demonstration-ritual
```

With `npm run dev` running on the fictional library, the first prints the two example documents and the second prints `content-type: application/pdf`.
