"""Repo 0012 service 22 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0012_22 = "0012-22-processing-unit"

@dataclass
class Rec_0012_22:
    id: int
    name: str
    qty: int = 22
    price_cents: int = 1200
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0012_22)

class Proc_0012_22:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0012_22, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0012/22")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0012_22}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0012_22]:
        return self._c.get(rid)

def report_0012_22(recs: list) -> str:
    s = Proc_0012_22().summarize(recs)
    return f"repo=0012 mod=22 n={s['n']} gross={s['gross']}"
