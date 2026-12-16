# Check coverage algorithms

This directory retains finite coverage algorithms from a separate implementation study that is excluded from this public edition. It contains no product runner or archived performance result.

Run the exhaustive kernel check from the repository root.

```sh
python3 -m testbed.model
```

The check compares a direct scan, subtraction of witnessed obligations and set inclusion on 53,196 finite inputs. The [Lean coverage law](../formal/TheoryLab/Coverage.lean) states the general equivalence under its explicit incidence assumptions.

[coverage.py](coverage.py) also compares first one-based witness positions from a scan and an inverse index. Its optional command accepts a local export of generated `MappingTrace*Data.tla` fixtures. The parser accepts only that narrow format. This edition includes no fixture export, timing claim or external repository instructions. Unit tests cover parsing, witness order, duplicate rows and absent keys without an export.
