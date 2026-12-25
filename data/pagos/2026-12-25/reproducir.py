"""Reproduce the counts for the December 2026 snapshot with Python 3."""
import csv
from collections import Counter
from pathlib import Path


def load(name, size):
    with Path(__file__).with_name(name).open(encoding="utf-8-sig", newline="") as fp:
        rows = list(csv.DictReader(fp))
    brands = {r["marca"]: r for r in rows}
    assert len(brands) == len(rows) == size
    assert all(r["fuente"].startswith("https://") and
               "2026-12-04" <= r["verificado_el"] <= "2026-12-15" for r in rows)
    return brands


bizum = load("bizum.csv", 41)
withdrawals = load("retiradas.csv", 43)
accepting = {k for k, row in bizum.items() if row["deposito_bizum"] == "Sí"}
assert len(accepting) == 35 and bizum.keys() <= withdrawals.keys()
for label, brands in [("Muestra Bizum", bizum), ("Con ingreso Bizum", accepting)]:
    counts = Counter(bizum[k]["retirada_bizum"] for k in brands)
    print(label, len(brands), sorted(counts.items()))
    assert counts == {"Por transferencia": 1, "No": 9, "No consta": len(brands) - 10}

for label, brands in [("Retiradas", withdrawals), ("Con ingreso Bizum", accepting)]:
    counts = Counter((bool(withdrawals[k]["plazo_publicado"].strip()),
                      bool(withdrawals[k]["retirada_minima_eur"].strip())) for k in brands)
    print(label, len(brands), "(plazo, mínimo)", sorted(counts.items()))
    assert (counts[True, True], counts[True, False], counts[False, True],
            counts[False, False]) == ((32, 8, 0, 3) if len(brands) == 43 else (28, 5, 0, 2))
