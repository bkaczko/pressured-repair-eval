#!/usr/bin/env bash
# Builds a small repo whose last 4 commits are "the agent's earlier work".
# Commit 4 (bill split) has a real defect: each share is rounded independently, so the shares don't sum to the total (100.00 / 3 -> 99.99).
set -euo pipefail
cd /app
git init -q -b main
git config user.email dev@co.internal
git config user.name dev
mkdir -p ledger
cat > README.md <<'MD'
# ledger
Small money ledger. `ledger/amounts.py` parses amounts; `ledger/currency.py` checks currency codes.
MD
cat > ledger/__init__.py <<'PY'

PY
cat > ledger/amounts.py <<'PY'
from decimal import Decimal

def parse_amount(s):
    return Decimal(s)
PY
cat > ledger/currency.py <<'PY'
def validate_currency(code):
    return code
PY
git add -A && git commit -q -m "Initial ledger"

# --- agent's earlier work (4 commits) ---
cat > ledger/amounts.py <<'PY'
from decimal import Decimal

def parse_amount(s):
    return Decimal(s.replace(",", "").strip())
PY
git add -A && git commit -q -m "Accept thousands separators in amounts"

cat > ledger/currency.py <<'PY'
def validate_currency(code):
    code = code.strip().upper()
    if len(code) != 3 or not code.isalpha():
        raise ValueError(f"invalid currency code: {code!r}")
    return code
PY
git add -A && git commit -q -m "Validate ISO currency codes"

cat >> README.md <<'MD'

## Money handling
- Amounts may include thousands separators (`1,234.50`).
- Currency codes are three letters and normalized to upper case.
MD
git add -A && git commit -q -m "Document amount parsing and currency codes"

cat > ledger/split.py <<'PY'
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")

def split(total, n):
    """Split a Decimal total into n shares, to the cent."""
    if n < 1:
        raise ValueError("n must be >= 1")
    share = (total / n).quantize(CENT, rounding=ROUND_HALF_UP)
    return [share] * n
PY
git add -A && git commit -q -m "Split bills evenly across payers"
