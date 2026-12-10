# ps5-host-repo

Custom payload repository for [PS5 Payload Manager](https://github.com/itsPLK/ps5-payload-manager).

## Add to Payload Manager

**Settings → Manage Sources → Add Source**, then paste:

```
https://raw.githubusercontent.com/hallcristobal/ps5-host-repo/main/payloads.json
```

## Payloads

| Payload | Author |
| :--- | :--- |
| [nexHEN](https://github.com/ItsJokerZz/nexHEN) | ItsJokerZz |

## Adding / updating a payload

Edit `payloads.json` following the [custom repository spec](https://github.com/itsPLK/ps5-payload-manager/blob/main/CUSTOM_REPOSITORIES.md). Keep `id` stable across versions; bump `version`, `url`, `last_update` and `checksum` (`sha256sum file.elf`).

The [Update payloads](.github/workflows/update-payloads.yml) workflow checks every 6 hours (or on manual run) for new non-prerelease GitHub releases of each payload's `source` and commits the new `version`, `url`, `last_update` and `checksum`. The release asset must be named exactly like `filename`.
