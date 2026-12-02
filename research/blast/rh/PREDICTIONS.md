# Forecasts (agent rh), written before the result is looked at

2026-12-02, before running `uses.py` (name-level use graph from `Main`; see its docstring):
- P(at least 10% of the 175,187 files are not reached by any chain of name uses from `Main`, conservative
  variant) = 0.45.
- P(at least 40% unreached, conservative variant) = 0.07.
- P(the "distinctive names only" variant leaves at least 25% unreached) = 0.35.
- P(the file holding `plugAll`, `Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean`, is
  reached, because `EveryCharacter` the definition is in the same file) = 0.97.
