# SigmaPack Builder Input Format

The builder expects a YAML document with a top-level `rules:` list.

## Rule schema (recommended)

Each rule supports:

- `title` (string, required)
- `id` (string, optional): if omitted, a UUIDv4 is generated
- `description` (string, optional)
- `status` (string, optional): `experimental` (default), `stable`, `test`
- `logsource` (mapping, required):
  - `product` (string, optional)
  - `service` (string, optional)
  - `category` (string, optional)
- `detection` (mapping, required):
  - `selection` (mapping, required): Sigma-style field operators allowed in keys, e.g. `command_line|contains`
  - `condition` (string, optional): defaults to `selection`
- `attack` (list, optional): MITRE context; each item can contain
  - `tactic` (string, optional), e.g. `Credential Access`
  - `technique_id` (string, optional), e.g. `T1110`
  - `technique` (string, optional), e.g. `Brute Force`
- `level` (string, optional): `low`, `medium`, `high`, `critical`
- `falsepositives` (list of strings, optional)

## Notes

- The builder converts `tactic` into a tag like `attack.credential_access`
- The builder converts `technique_id` into a tag like `attack.t1110`
- The builder does **not** validate that IDs exist in the MITRE knowledge base (offline by design)
