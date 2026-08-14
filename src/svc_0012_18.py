"""Repo 0012 service 18 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0012_18 = "0012-18-processing-unit"

@dataclass
class Rec_0012_18:
    id: int
    name: str
    qty: int = 18
    price_cents: int = 1200
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0012_18)

class Proc_0012_18:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0012_18, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0012/18")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0012_18}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0012_18]:
        return self._c.get(rid)

def report_0012_18(recs: list) -> str:
    s = Proc_0012_18().summarize(recs)
    return f"repo=0012 mod=18 n={s['n']} gross={s['gross']}"
