# 001 — Baseline features and evaluation protocol

- **Status:** Accepted

## Context
The first model reached 98.7% accuracy thanks to `p1_hp_remaining`, a post-battle column (leakage). We need a baseline that only uses information available **before** the battle, and a protocol that makes such mistakes visible.

## Options
1. Raw stats of both Pokémon (12 features)
2. **Stat differences first − second (6 features) + legendary flags**
3. Gradient boosting on everything

## Decision
Option 2 with logistic regression: symmetric, interpretable, hard to overfit. Evaluated with 5-fold cross-validation (mean ± std, accuracy + ROC AUC) and always compared to a dummy classifier. Post-battle columns are listed in `POST_BATTLE_COLUMNS` and dropped explicitly.

## Consequences
- Baseline: 0.767 accuracy (dummy 0.513).
- Type advantages are not modelled yet (next iteration).
