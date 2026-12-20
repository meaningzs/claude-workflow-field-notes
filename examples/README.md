# Synthetic handoff gate

The examples model a single fictional document task. This project deliberately avoids real Claude calls, external tools and private identifiers.

Run from the repository root:

```sh
python3 examples/validate_handoff.py examples/valid_handoff.json
python3 examples/validate_handoff.py examples/invalid_same_reviewer.json
python3 -m unittest discover -s tests -v
```

Exit code 0 means the local envelope passed structural/promotion checks; 1 means it was rejected; 2 means the file could not be decoded. A pass is not a verification of a real review, provider identity, artifact, authorization, or external receipt. These must be independently established by a production executor. IDs are deliberately fictional.

The gate checks completed/promoted states, not a full scheduler or complete production schema. A blocked review can be retained as a non-promotable record.
