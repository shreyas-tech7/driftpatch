# Scope

driftpatch uses a model only in the optional LLM proposer. This file says what the tool may do on its own and what needs a person.

## It may

- Read two OpenAPI specs and a client folder.
- Write a diff, PR text and a verification report to the output folder (`out/run` by default).
- Copy the client to a temp folder and run the client's own tests there against a loopback mock server.
- In LLM record mode only, send the prompt to one model endpoint over https and save the answer under `fixtures/llm/`.
- In `census` only, download public spec files over https.

## It must never

- Push, tag, open a pull request or post anywhere. The guard blocks any git command that mentions push.
- Change the original client folder. Patches are applied only to a temp copy.
- Write to a test file or to a path outside the files it was given. Such a model answer is refused.
- Pass keys or tokens to the client's tests. Their environment is an allow list.
- Open a network connection outside loopback and the model host, except in `census`.
- Print, log or save a key.

## A person must say yes before

- Applying `patch.diff` to a real client.
- Merging any pull request built from driftpatch output.
- Running record mode, because it uses a key and an outside service.
- Running `census`, because it goes online without the guard.

## Checks

Each case in `evals/cases.jsonl` names the test that proves it. `tests/test_evals.py` checks that every named test exists.
