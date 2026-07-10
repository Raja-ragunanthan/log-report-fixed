# log-report

A small Terminal-Bench 2 (Harbor) task, repaired for the Dynamo "fix the broken task" assessment. The agent gets an Apache-style access log at `/app/access.log` and has to write a summary to `/app/report.json` with three fields: `total_requests`, `unique_ips` and `top_path`.

## Layout

Standard TB2 shape: `task.toml` (manifest), `instruction.md` (the agent prompt), `environment/` (digest-pinned Dockerfile plus the input log), `solution/` (oracle, `solve.sh` runs `solve.py`), `tests/` (`test.sh` runs pytest, one test per numbered instruction criterion, reward and ctrf written to `/logs/verifier/`).

## What was fixed vs the broken original

- `artifacts` was a string pointing at the wrong file; now a top-level array naming `/app/report.json`.
- Base image was `python:latest`; now the approved python 3.13 slim image pinned by sha256 digest.
- The reference solution (`solution_hint.py`) was copied into the agent image; removed entirely.
- The verifier only checked that the report existed and was non-empty; it now parses the JSON and asserts the exact expected values (6 requests, 3 unique IPs, top path `/index.html`) plus an exact key-set check.
- `test.sh` wrote the reward to `/app/reward.txt` and never emitted ctrf; it now writes both `reward.txt` and `ctrf.json` to `/logs/verifier/`.
- The instruction was three vague sentences; it now states the absolute paths, the exact JSON schema and four numbered criteria that map 1:1 onto the tests.

## Verification

```
harbor run -p . --agent oracle   # reward 1.0
harbor run -p . --agent nop      # reward 0.0
```

Both verified locally, and a deliberately bugged oracle (off-by-one request count) scores reward 0 with exactly the matching test failing.
