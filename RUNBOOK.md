# Runbook

driftpatch is a local command line tool. Nothing runs as a server and nothing is deployed.

## Start

```bash
./init.sh                 # makes .venv, installs, lints, runs every test offline
source .venv/bin/activate
driftpatch run examples/acme/specs/acme-orders-v1.json examples/acme/specs/acme-orders-v2.json examples/acme/clients/python
```

You need Python 3.11 or newer and Node 22 or newer. oasdiff is optional.

## Stop

Press Ctrl+C. A run starts a loopback mock server and child test processes. Both stop when the run ends, and every child process has a timeout.

## Deploy

There is no deploy. A release is a tag on `main` and a GitHub release, made by the owner. See `docs/HUMAN_STEPS.md`. The package is not on PyPI.

## Roll back

1. Find the merge commit of the change on `main`.
2. Run `git revert -m 1 <merge-sha>` on a new branch.
3. Run `./init.sh`, push the branch and open a pull request.

The rollback point for the December 2026 cleanup is the `main` head before it merged. It is recorded in the cleanup pull request.

## Check health

- `./init.sh` ends with `init.sh: all checks passed`.
- `.venv/bin/driftpatch readme --check` says the README matches the results files.
- The CI badge on the README is green.

## Rotate a key

Only LLM record mode uses a key. It is read from `GROQ_API_KEY` by default, or from the variable named by `--llm-key-env`. No key lives in the repo or in CI. The owner does these steps:

1. Make a new key in the model provider's console.
2. Put it in your shell or in a local `.env` file. Never commit it.
3. Delete the old key in the provider's console.
4. Run `driftpatch bench --proposer llm --llm-mode record` once to check the new key.

## Common errors

| Message | Cause | Fix |
| --- | --- | --- |
| `init.sh: Node 22 or newer is needed` | Node is missing or old | Install Node 22 |
| `driftpatch: error: no recording for prompt` | Replay mode found no saved answer in `fixtures/llm/` | Use `--proposer rule`, or record answers first with a key |
| `driftpatch: error: record mode is blocked` | The model endpoint refused the call | Check the key and the endpoint URL |
| `driftpatch: error: frozen file changed` | A benchmark case or sample client was edited | Revert the edit, or rebuild with `scripts/make_cases.py` and record why |
| `README.md is out of date` | Results changed but the README did not | Run `driftpatch readme` |
| `GuardViolation` | Code tried to push or reach the network during a run | This is the guard working. Find the call and remove it |
| `oasdiff is not installed` | Optional tool missing | Ignore it, or install oasdiff with Go |
