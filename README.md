# Python Decorators: 7 Patterns You'll Actually Use

Code for my Medium post. One file per pattern, standard library only.

| File | Pattern |
|---|---|
| `p1_wraps.py` | `functools.wraps` (before/after) |
| `p1b_typed.py`, `p1c_typed_bad.py` | typed decorator with `ParamSpec` (run `mypy p1c_typed_bad.py` to see the error) |
| `p2_timer.py` | timing with `perf_counter` |
| `p3_retry.py` | retry with exponential backoff (decorator with arguments) |
| `p4b_nocache.py`, `p4_cache.py` | no cache vs `functools.lru_cache` |
| `p5_validate.py` | input validation with `inspect.signature` + `apply_defaults` |
| `p6_registry.py` | registry decorator |
| `p7_async.py` | one decorator for sync and async functions |
| `p8_stacking.py` | stacking order (bonus) |
| `p9_class_stateful.py` | class-based decorator with state (bonus) |

```bash
./run_all.sh                 # runs every example, compare with expected_output.txt
pip install mypy && mypy p1c_typed_bad.py
```
Tested on Python 3.13. Timings will differ on your machine.
