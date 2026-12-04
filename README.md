[![tests](https://github.com/Liqem/coding-practice/actions/workflows/tests.yml/badge.svg)](https://github.com/Liqem/coding-practice/actions/workflows/tests.yml)

# Coding Practice

Deliberate practice in algorithms, C++ and machine learning engineering, built test-first.

## Approach

- For every problem I write pytest tests covering edge cases before writing the solution.
- Where it fits, I use property-based testing (Hypothesis) to check solutions against brute-force versions.
- I record what I missed in `practice_log.csv` so I can see patterns in my mistakes.

## What's here

| Path | Contents |
| --- | --- |
| `algorithms/` | Problems grouped by pattern, one file per problem with its tests alongside |
| `cpp/` | C++ exercises, one subfolder per topic, built with strict warnings |
| `ml/` | PyTorch notebooks and scripts, including testing ML code |
| `practice_log.csv` | Log of time taken, first-attempt result, missed edge cases and lessons |

## Progress

| Month | Problems solved | Passed first time | Topics covered |
| --- | --- | --- | --- |
| December 2026 | | | |

## Running it

```
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

To start a new problem:

```
python new_problem.py 217 contains-duplicate arrays_hashing
```
