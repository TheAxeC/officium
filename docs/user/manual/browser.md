# The browser build

The browser build is a SvelteKit application with a small Node server. The server reads the library from the repository folder and serves it to the page through four endpoints; the page renders the reader in the browser, with no server-side rendering.

## Run the development server

```sh
npm install
npm run dev
```

`npm run dev` runs `vite dev` on `127.0.0.1`, at the port Vite prints, `5173` unless that port is taken. Open that address.

## Run the built server

```sh
npm run build
node build
```

`npm run build` runs `vite build` with the Node adapter, `@sveltejs/adapter-node`, and writes the server to `build/`. The adapter is used unless `OFFICIUM_DESKTOP` is set to `1`, which [the desktop build](desktop.md) does. `node build` runs `build/index.js`.

The built server listens on the host and the port its environment gives, `HOST` and `PORT`, and on `0.0.0.0` and port `3000` when they are unset. `0.0.0.0` accepts connections from other machines of the network; to keep a personal library on this machine only, run it as:

```sh
HOST=127.0.0.1 node build
```

Run `node build` from the repository root: the server reads `rituals/` and `examples/rituals/` from the folder it is started in.

## What the server serves

| Endpoint                                         | What it returns                                                       |
| ------------------------------------------------ | --------------------------------------------------------------------- |
| `GET /api/catalogue`                             | the library's validated documents, as JSON, in library order          |
| `GET /api/source/<document>`                     | the document's source PDF                                             |
| `GET /api/answer-image/<document>/<block>`       | the `answer_image` of a pair                                          |
| `GET /api/entry-image/<document>/<entry>/<part>` | the image of the content part at index `<part>` of a role-based entry |

[The endpoint reference](../reference/endpoints.md) gives each with its headers and its errors. Each request reads and validates the library again, so a changed document is shown on the next page load without a restart.

## Errors

- **A refused document.** The validator's message, with the document's path and the field, is logged in the terminal of the server process, `npm run dev` or `node build`. The page shows **De bibliotheek kon niet worden geladen** and `HTTP <status>`. [The library manual](library.md) lists the messages.
- **An unknown document, block or entry.** `/api/source/...` answers `404` with `Bronbestand niet gevonden.`, and the image endpoints answer `404` with `Afbeelding niet gevonden.`
- **An empty library.** With no document in `rituals/` or `examples/rituals/`, the page shows **Kies uw documentenmap** and `Selecteer de map die de documenten, bronnen en afbeeldingen bevat.`

## Example

```sh
npm run build
HOST=127.0.0.1 PORT=8080 node build
```

Open `http://127.0.0.1:8080`: the reader shows the fictional documents of `examples/rituals/`, or the personal documents when `rituals/` holds some.
