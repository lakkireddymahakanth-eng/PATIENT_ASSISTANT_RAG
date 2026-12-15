# Evaluation datasets

The safety and golden JSONL datasets are synthetic and versioned. `golden.jsonl` is automatically
drafted with a needs-review flag; a user must spot-check at least 20 rows before these references
are treated as authoritative.

Run:

```bash
python -m evals.run
```
