# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

- Read PROJECT_CONTEXT.md next, then PROGRESS.md, feature_list.json and DECISIONS.md.
- Run `./init.sh` before and after any change. It makes `.venv`, installs the package with its dev tools, runs ruff and runs every test offline.
- Never type numbers into README.md. Run `.venv/bin/driftpatch readme` to rewrite its tables from `results/`.
- A driftpatch run never pushes, tags or opens a pull request. The guard in `src/driftpatch/guard.py` blocks git push and outside network calls. Keep it that way.
- Tests run offline. A conftest guard fails any connection that is not loopback.
- Every subprocess call needs a timeout.
- New tracked files need a line in `docs/WALKTHROUGH.md`. A test checks it.
- Docs use no em dashes, no dashes as punctuation and no semicolons. A test checks it.

### Commands

| Task | Command |
| --- | --- |
| Install, lint and test | `./init.sh` |
| Lint only | `.venv/bin/python -m ruff check src tests scripts` |
| Test only | `.venv/bin/python -m pytest` |
| Build | No separate build. `pip install -e ".[dev]"` inside `init.sh` installs the `driftpatch` command. |
| Run the pipeline | `.venv/bin/driftpatch run OLD_SPEC NEW_SPEC CLIENT_DIR` |
| Run the benchmark | `.venv/bin/driftpatch bench --proposer rule` |
| Rewrite README tables | `.venv/bin/driftpatch readme` (CI runs `readme --check`) |
| Other CI checks | `scripts/make_cases.py --check`, `scripts/make_site.py --check`, `scripts/make_social_preview.py --check`, `scripts/check_links.py` |

Needs Python 3.11 or newer and Node 22 or newer. oasdiff is optional.

### Folder map

- `src/driftpatch/`: the package. `pipeline.py` is the state machine, `guard.py` is the no push and no network guard.
- `tests/`: pytest suite, offline.
- `examples/acme/`: an invented API spec and two sample clients (Python and TypeScript).
- `bench/cases/`: the frozen benchmark cases, checked by `bench/MANIFEST.sha256`.
- `fixtures/llm/`: recorded model answers for replay mode (empty for now).
- `results/`: benchmark and census JSON. The README reads numbers only from here.
- `scripts/`: case builder, site and social preview builders, link checker, demo script.
- `docs/`: walkthrough, census, release check, build prompt, results page.
- `evals/cases.jsonl`: behaviour cases for the LLM proposer and the guard, each tied to a test.
