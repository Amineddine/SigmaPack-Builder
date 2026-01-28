![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

# SigmaPack Builder

**SigmaPack Builder** converts **ATT&CK-tagged detection rules** (your internal format) into a **Sigma-like YAML rule pack** you can publish, version, and ship to a SOC.

It’s intentionally pragmatic: you write rules once (with MITRE ATT&CK context), then generate:
- one Sigma-like YAML file per rule
- a pack index (`pack.yml`) for easy packaging/release

> Defensive tooling for detection engineering workflows (Blue Team / SOC). Not an offensive tool.

## Features

- ✅ Converts a single `rules.yaml` into a pack of Sigma-like rules
- ✅ Emits `tags` such as `attack.t1110` and `attack.credential_access`
- ✅ Stable filenames (slugified titles)
- ✅ Basic validation + helpful CLI output
- ✅ Works great with ATT&CK-tagged rule sources (including outputs you design yourself)

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
pip install -e .
```

## Quick Start

Build a pack from the included sample input:

```bash
sigmapack build --input data/sample_tagged_rules.yaml --out dist --pack-name "starter-pack" --author "Amineddine"
```

You’ll get output like:

```
dist/
  pack.yml
  rules/
    ssh_bruteforce.yml
    powershell_encodedcommand.yml
    suspicious_sudo.yml
```

## Input Format

The default input is a YAML file with this shape:

```yaml
rules:
  - title: SSH Brute Force
    description: Detects repeated failed SSH logins.
    logsource:
      product: linux
      service: auth
    detection:
      selection:
        message|contains:
          - "Failed password"
          - "Invalid user"
      condition: selection
    attack:
      - tactic: Credential Access
        technique_id: T1110
        technique: Brute Force
    level: medium
    falsepositives:
      - Users typing passwords wrong
```

See: `docs/FORMAT.md` for the full schema and best practices.

## Output Example (Sigma-like)

One generated rule will look like:

```yaml
title: SSH Brute Force
id: 9a1c0a3f-5d0f-4a3b-9a2c-1b0c0e8d2d13
status: experimental
description: Detects repeated failed SSH logins.
author: Amineddine
date: 2026-01-28
logsource:
  product: linux
  service: auth
detection:
  selection:
    message|contains:
      - Failed password
      - Invalid user
  condition: selection
falsepositives:
  - Users typing passwords wrong
level: medium
tags:
  - attack.t1110
  - attack.credential_access
```

## CLI

```bash
sigmapack build --input <rules.yaml> --out <dir> [--pack-name <name>] [--author <name>]
sigmapack validate --input <rules.yaml>
```

## Portfolio Notes

This repo demonstrates:
- detection engineering tooling (rules → deployable pack)
- MITRE ATT&CK mapping discipline (tactic/technique tags)
- clean CLI design and packaging (Python project layout)

## License

MIT License.
