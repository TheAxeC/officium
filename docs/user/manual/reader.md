# The reader

The reader is the interface the browser build, the desktop application and the oculus app share. It shows one document of the library at a time, whole, and an index beside it: the contributions of the selected role in a role-based document, or the questions of a question-and-answer document. Every string it shows comes from `config/text.yml`, so the labels below are the Dutch ones that file holds.

## The header

- **Document**: the selector of the library's documents, in library order (their `order`, then their title). Choosing a document selects its first role, clears the current item and sets the section selector to its first section.
- **Rol**: the role selector, shown for a role-based document (`document_type: ritual`) only. Choosing a role clears the current item.
- **Bibliotheek**: in the desktop application only, the button that chooses another library folder. See [the desktop manual](desktop.md).
- The progress, such as `3 van 12 bijdragen`: the position of the current item in the index.
- **Bijdragen** or **Vragen**: the button that opens the index on a narrow screen. While the index is open it reads **Sluiten**.

## The index

For a role-based document the index, headed **Bijdragen**, lists each contribution of the selected role in document order:

- a `speech` entry whose `speaker` is the role;
- an `action` entry whose `roles` list holds the role.

A `direction` or `text` entry is never a contribution, and an entry that only addresses a role in its text is not one either. A role with no contribution shows `Voor deze functie zijn geen bijdragen vastgelegd.`

For a question-and-answer document (`document_type: catechism`) the index, headed **Vragen**, lists each `pair` and each `prompt` block. A `text` block stays in the document and is not indexed.

Each item shows its section's title, its text and its page: `p. <printed page>` when the entry has a `printed_page`, and `PDF <pdf page>` otherwise. Choosing an item makes it the current item and scrolls the document to it.

## Moving through the document

- The arrows above the document, **Vorige** and **Volgende**, move to the previous and the next item of the index, with the position shown between them as `3 / 12`. With no current item, **Volgende** goes to the first item and **Vorige** to the last.
- **Sectie**: the section selector, shown when the document has more than one section. Choosing a section scrolls the document to it.
- The document scrolls in its own pane; the header and the arrows stay in place.

## The document

A role-based document shows each entry with its kind: **Gesproken tekst** for a speech, with the speaker's role above the text; **Handeling** for an action, with the roles it is assigned to; **Regie** for a direction; **Toelichting** for a text entry. Each contribution of the selected role is highlighted and carries the badge **Bijdrage**, and the current item is marked. An image part of an entry is drawn in the text flow (`display: inline`) or centred on its own line (`display: block`).

A question-and-answer document shows a `text` block as **Toelichting**, and a `prompt` or a `pair` as **Vraag**, with a pair's answer under **Antwoord**: its text, or its `answer_image`.

## The source link

Each entry and block carries its page as a link to the source PDF. What the link does depends on the build:

- in the browser build it opens `/api/source/<document id>#page=<pdf page>` in a new tab;
- in the desktop application it opens the PDF in the operating system's default application;
- in the oculus app it opens the PDF in the oculus file viewer at the PDF page.

## The reading position

The reader keeps the document, the role and the current item, and restores them on the next start when the document is still in the library. A stored role that the document no longer has falls back to its first role, and a stored item that is no longer in the index is dropped.

- The browser build and the desktop application store the position in the browser storage of the page, under the key `officium.reader.v1`, as `{"version": 1, "documentId": ..., "roleId": ..., "itemId": ...}`.
- The oculus app stores the same value through the oculus bridge, per oculus tab. See [the oculus manual](oculus.md).

## Example

With the fictional library of `examples/rituals/`, choose `Demonstratiescript` under **Document** and `Voorzitter` under **Rol**: the index lists the chair's speeches, and **Volgende** marks the first of them in the document. Choose `Demonstratiecatechismus`: the role selector goes away and the index lists the questions.
