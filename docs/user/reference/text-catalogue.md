# The text catalogue

Every string the interface shows is a key of `config/text.yml`. The keys are listed in `src/lib/data/text.ts`, and each build checks the file when it starts: a key that is missing or empty stops the build's page with `config/text.yml: <key>: expected a nonempty string`, and a file that is not a mapping with `config/text.yml: expected a mapping`. A key the list does not name is ignored. Each key is a string with no default.

Each build reads the file into its page when it is built, so a changed string is shown after the next build, or at once under `npm run dev`.

| Key                     | Value in `config/text.yml`                                                      | Where it is shown                                                          |
| ----------------------- | ------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `app.title`             | Officium                                                                        | the page title and the header wordmark                                     |
| `app.subtitle`          | Gestructureerde documenten bestuderen met behoud van de volledige context.      | the page description of the browser build                                  |
| `library.choose`        | Kies documentenmap                                                              | the desktop button that opens the folder picker                            |
| `library.change`        | Bibliotheek                                                                     | the desktop header button that chooses another library                     |
| `library.loading`       | Bibliotheek laden...                                                            | the screen while the library loads                                         |
| `library.none_title`    | Kies uw documentenmap                                                           | the heading of the screen with no document                                 |
| `library.none_body`     | Selecteer de map die de documenten, bronnen en afbeeldingen bevat.              | the text of the screen with no document, in the browser and desktop builds |
| `library.error_title`   | De bibliotheek kon niet worden geladen                                          | the heading of the screen of a library that cannot be loaded               |
| `oculus.none_body`      | Er zijn geen documenten gevonden in rituals/ of examples/rituals/ van deze map. | the text of the oculus screen with no document                             |
| `oculus.source_failed`  | Het bronbestand kon niet worden geopend                                         | the oculus notice when the source PDF cannot be opened                     |
| `oculus.state_failed`   | De leespositie kon niet worden bewaard                                          | the oculus notice when the reading position cannot be kept                 |
| `reader.document`       | Document                                                                        | the label of the document selector                                         |
| `reader.role`           | Rol                                                                             | the label of the role selector                                             |
| `reader.ritual`         | Script                                                                          | the kind shown above a role-based document's title                         |
| `reader.catechism`      | Studiegids                                                                      | the kind shown above a question-and-answer document's title                |
| `reader.contributions`  | Bijdragen                                                                       | the heading of the index of a role-based document                          |
| `reader.questions`      | Vragen                                                                          | the heading of the index of a question-and-answer document                 |
| `reader.close`          | Sluiten                                                                         | the button that closes the index or a notice                               |
| `reader.of`             | van                                                                             | the word between the position and the count in the header                  |
| `reader.previous`       | Vorige                                                                          | the label of the previous-item arrow                                       |
| `reader.next`           | Volgende                                                                        | the label of the next-item arrow                                           |
| `reader.source`         | Bron                                                                            | the start of a source link's accessible name                               |
| `reader.page`           | Pagina                                                                          | not shown by any view                                                      |
| `reader.page_short`     | p.                                                                              | the prefix of a printed page label                                         |
| `reader.pdf_page_short` | PDF                                                                             | the prefix of a PDF page number                                            |
| `reader.section`        | Sectie                                                                          | the label of the section selector                                          |
| `reader.speech`         | Gesproken tekst                                                                 | the kind of a speech entry                                                 |
| `reader.action`         | Handeling                                                                       | the kind of an action entry                                                |
| `reader.direction`      | Regie                                                                           | the kind of a direction entry                                              |
| `reader.text`           | Toelichting                                                                     | the kind of a text entry or block                                          |
| `reader.contribution`   | Bijdrage                                                                        | the badge of a contribution of the selected role                           |
| `reader.question`       | Vraag                                                                           | the kind of a prompt or a pair                                             |
| `reader.answer`         | Antwoord                                                                        | the label of a pair's answer                                               |
| `reader.empty`          | Voor deze functie zijn geen bijdragen vastgelegd.                               | the index of a role with no contribution                                   |

Every value is Dutch. A change of language is a change of these values; the reader lowercases the index heading for the progress in Dutch (`toLocaleLowerCase('nl')`, `src/lib/views/Reader.svelte`).

The messages of the endpoints, of the desktop application's library loader and of the validator are not in the catalogue: they are written in their source files, as [the endpoint reference](endpoints.md), [the desktop manual](../manual/desktop.md) and [the library manual](../manual/library.md) give them.

## Example

To show the role selector as `Functie`:

```yaml
reader.role: Functie
```
