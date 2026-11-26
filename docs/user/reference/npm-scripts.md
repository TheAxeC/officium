# The npm scripts

Every command of Officium is an npm script of `package.json`, run from the repository root as `npm run <script>`, or `npm test` for `test`.

| Script                | Runs                                                         | What it does                                                                                                                                |
| --------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `dev`                 | `vite dev`                                                   | the browser build's development server on `127.0.0.1`, port `5173` unless taken                                                             |
| `build`               | `vite build`                                                 | the browser build's server into `build/`, with the Node adapter; run it with `node build`                                                   |
| `build:desktop`       | `cross-env OFFICIUM_DESKTOP=1 vite build`                    | the desktop build's static page into `build/`; `tauri:build` runs it                                                                        |
| `build:oculus`        | `vite build --config vite.oculus.config.ts`                  | the oculus app into `.oculus/apps/officium/`                                                                                                |
| `tauri`               | `tauri`                                                      | the Tauri command line, with its own arguments after `--`                                                                                   |
| `tauri:dev`           | `tauri dev`                                                  | the desktop application on the development server                                                                                           |
| `tauri:build`         | `tauri build`                                                | the public desktop packages                                                                                                                 |
| `tauri:build:private` | `tauri build --config src-tauri/tauri.private.conf.json`     | the desktop packages with the ignored `rituals/` bundled                                                                                    |
| `preview`             | `vite preview`                                               | Vite's preview server                                                                                                                       |
| `check`               | `svelte-kit sync && svelte-check --tsconfig ./tsconfig.json` | the type check of the TypeScript and Svelte files                                                                                           |
| `lint`                | `eslint .`                                                   | ESLint with `eslint.config.js`                                                                                                              |
| `test`                | `vitest run`                                                 | vitest over `tests/**/*.test.ts`: data, reader, server, oculus, architecture, and privacy                                                   |
| `test:browser`        | `playwright test`                                            | Playwright in Chrome over `tests/browser/`: the app on `npm run dev` at 127.0.0.1:8793, and the oculus build served under the oculus policy |
| `format`              | `prettier --write .`                                         | rewrites every file Prettier formats                                                                                                        |
| `format:check`        | `prettier --check .`                                         | fails when a file is not formatted as `.prettierrc` says                                                                                    |

Before a change is reported as verified, `npm test`, `npm run test:browser`, `npm run check`, `npm run lint`, `npm run build`, `npm run format:check` and `npm run build:oculus` pass, as the README's "Verify" lists.

## Example

```sh
npm run build
node build
```

builds the browser server and runs it on `0.0.0.0:3000`, as [the browser manual](../manual/browser.md) gives.
