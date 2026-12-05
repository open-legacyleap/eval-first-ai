---
name: seal-evidence
description: Produce a dated, tamper-evident evidence bundle for an evaluation report - raw runs, task suites, code bundles, a recompute script, a SHA-256 manifest, a seal file and an RFC 3161 timestamp. Use before any evaluation result leaves the team.
---

# Seal the evidence for a report

Each report gets a **new dated folder** `bundle-YYYY-MM-DD/`. An existing bundle, its seal and its
timestamp are never edited or regenerated; the plugin's guard hook blocks it.

## 1. Freeze the results

- Commit the code that produced them; note the commit and whether any run used uncommitted code.
- Write `analysis/aggregate.py` that recomputes every number in the report from the bundle's
  `data/` alone, with the stated aggregation rule and a fixed seed for any bootstrap. Check it
  agrees with the report.
- Run the `results-auditor` agent on the report text.

## 2. Assemble the bundle

| Path | Contents |
|---|---|
| `data/` | all raw runs, unfiltered, and the task suites |
| `code/` | `git bundle create <name>.bundle --all` for each repository; commit logs |
| `analysis/` | `aggregate.py` and its output |
| `README.md` | contents, confidentiality, how to verify |

```bash
cd bundle-YYYY-MM-DD
find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 shasum -a 256 > MANIFEST.sha256
shasum -a 256 MANIFEST.sha256    # the root hash, quoted in the report
```

## 3. Seal and timestamp

```bash
printf 'Root hash: %s\nDate: %s\n' "$(shasum -a 256 MANIFEST.sha256 | cut -d' ' -f1)" "$(date -u +%FT%TZ)" > ../SEAL-YYYY-MM-DD.txt
openssl ts -query -data ../SEAL-YYYY-MM-DD.txt -sha256 -cert -out ../SEAL-YYYY-MM-DD.tsq
curl -s -H 'Content-Type: application/timestamp-query' --data-binary @../SEAL-YYYY-MM-DD.tsq <TSA URL> -o ../SEAL-YYYY-MM-DD.tsr
```

Ask the person which timestamp authority to use before sending anything to it.

## 4. Confidentiality

A bundle that contains customer material is internal only: share it with people cleared for that
customer, in an access-controlled place, original untouched. Only the report goes outside.
