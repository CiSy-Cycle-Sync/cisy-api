import math
import statistics
from collections.abc import Iterable
from datetime import date, timedelta

from app.domain.models.cycle_stats import CycleStats
from app.domain.models.menstruation import Menstruation

# Days without bleeding that may lie inside one menstruation (1st, 2nd, 4th = one menstruation).
MAX_SKIPPED_DAYS_IN_MENSTRUATION = 1
# A menstruation whose last day is at most this many days before today may still be ongoing.
ONGOING_MENSTRUATION_DAYS = 1


def group_into_menstruations(days: Iterable[date]) -> list[Menstruation]:
    """Returns the menstruations sorted by start, oldest first."""
    menstruations: list[Menstruation] = []
    for day in sorted(set(days)):
        if menstruations and (day - menstruations[-1].end).days <= MAX_SKIPPED_DAYS_IN_MENSTRUATION + 1:
            menstruations[-1] = Menstruation(start=menstruations[-1].start, end=day)
        else:
            menstruations.append(Menstruation(start=day, end=day))
    return menstruations


def calculate_cycle_stats(days: Iterable[date], today: date, cycles: int | None) -> CycleStats:
    """`cycles` limits both averages to the most recent values; None uses all of them."""
    menstruations = group_into_menstruations(d for d in days if d <= today)
    if not menstruations:
        return CycleStats(None, None, None, cycle_count=0, period_count=0)

    starts = [m.start for m in menstruations]
    cycle_lengths = [(b - a).days for a, b in zip(starts, starts[1:])]

    completed = menstruations
    if menstruations[-1].end >= today - timedelta(days=ONGOING_MENSTRUATION_DAYS):
        completed = menstruations[:-1]
    period_lengths = [m.length for m in completed]

    cycle_lengths = _most_recent(cycle_lengths, cycles)
    period_lengths = _most_recent(period_lengths, cycles)

    return CycleStats(
        last_period_start=menstruations[-1].start,
        average_cycle_length=_rounded_median(cycle_lengths),
        average_period_length=_rounded_median(period_lengths),
        cycle_count=len(cycle_lengths),
        period_count=len(period_lengths),
    )


def _most_recent(values: list[int], count: int | None) -> list[int]:
    return values if count is None else values[-count:]


def _rounded_median(values: list[int]) -> int | None:
    if not values:
        return None
    # Round half up; round() would turn 28.5 into 28.
    return math.floor(statistics.median(values) + 0.5)
