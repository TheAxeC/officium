# The environment

## Environment variables

| Variable           | Read by                                                   | Type and default                  | What it does                                                                                     |
| ------------------ | --------------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------ |
| `OFFICIUM_DESKTOP` | `svelte.config.js`                                        | `1` or unset; unset               | `1` builds the page as static files for the desktop application; `npm run build:desktop` sets it |
| `HOST`             | the built server, `node build` (`@sveltejs/adapter-node`) | a host name or address; `0.0.0.0` | the address the built browser server listens on                                                  |
| `PORT`             | the built server, `node build` (`@sveltejs/adapter-node`) | a port number; `3000`             | the port the built browser server listens on                                                     |

## The secrets of the desktop workflow

`.github/workflows/desktop-build.yml` reads these repository secrets as environment variables of each job. A package is signed when its platform's secrets exist, and is built unsigned otherwise. Signing credentials never belong in the repository.

| Secret                         | Platform | What it is                                                  |
| ------------------------------ | -------- | ----------------------------------------------------------- |
| `APPLE_CERTIFICATE`            | macOS    | the signing certificate                                     |
| `APPLE_CERTIFICATE_PASSWORD`   | macOS    | its password                                                |
| `APPLE_SIGNING_IDENTITY`       | macOS    | the signing identity                                        |
| `APPLE_ID`                     | macOS    | the Apple ID of notarization                                |
| `APPLE_PASSWORD`               | macOS    | its password                                                |
| `APPLE_TEAM_ID`                | macOS    | the team of notarization                                    |
| `WINDOWS_CERTIFICATE`          | Windows  | the Authenticode certificate, base64-encoded PFX            |
| `WINDOWS_CERTIFICATE_PASSWORD` | Windows  | its password                                                |
| `WINDOWS_TIMESTAMP_URL`        | Windows  | the timestamp server; Windows signs only when it is set too |
| `LINUX_GPG_PRIVATE_KEY`        | Linux    | the GPG private key that signs the AppImage and the RPM     |
| `LINUX_GPG_KEY_ID`             | Linux    | the key's id                                                |
| `LINUX_GPG_PASSPHRASE`         | Linux    | its passphrase                                              |

## Example

```sh
HOST=127.0.0.1 PORT=8080 node build
```

runs the built browser server on this machine only, at `http://127.0.0.1:8080`.
