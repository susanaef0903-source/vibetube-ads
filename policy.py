"""Offline version of the Dawn Cup bidding rule for fictional auctions."""
import csv
from pathlib import Path


def compute_bid(context):
    price = getattr(context, "market_price", None)
    if price is None:
        price = getattr(context, "p90", 2.5)
    budget = getattr(context, "total_budget", 2500.0)
    funds = getattr(context, "budget_remaining", budget)
    hours = getattr(context, "hours_remaining", 24)
    duration = getattr(context, "flight_duration_hours", 24)
    if min(budget, funds, hours, duration) <= 0:
        return 0.0
    gap = (funds - hours / duration * budget) / budget
    pace = 1.06 + min(0.35, gap * 1.8) if gap > 0 else 0.98
    period = getattr(context, "daypart", "primetime")
    factor = {"primetime": 1.12, "late_night": 0.92}.get(period, 1)
    ceiling = getattr(context, "max_bid_ceiling", 10.0)
    return min(ceiling, max(0.50, price * 1.08 * pace * factor))


if __name__ == "__main__":
    from types import SimpleNamespace
    with Path(__file__).with_name("market.csv").open() as data:
        rows = list(csv.DictReader(data))
    assert sum(int(r["auctions"]) for r in rows) == 54_600_000
    assert compute_bid(SimpleNamespace(hours_remaining=0)) == 0
    assert compute_bid(SimpleNamespace(market_price=100)) == 10
    for row in rows:
        sample = SimpleNamespace(daypart=row["daypart"], p90=float(row["market_p90_cpm"]))
        print(row["daypart"], "sample bid", round(compute_bid(sample), 2))
    print("Recorded impression lift", format(493502 / 295323 - 1, ".1%"))
