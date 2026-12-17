from datetime import date, timedelta

from app.domain.models.menstruation import Menstruation
from app.domain.services.cycle_stats_calculator import (
    calculate_cycle_stats,
    group_into_menstruations,
)

TODAY = date(2026, 12, 17)


def period(start: date, length: int) -> list[date]:
    return [start + timedelta(days=i) for i in range(length)]


def periods(first_start: date, cycle_lengths: list[int], length: int = 5) -> list[date]:
    """One period at first_start, then one after each cycle length."""
    days = period(first_start, length)
    start = first_start
    for cycle_length in cycle_lengths:
        start += timedelta(days=cycle_length)
        days += period(start, length)
    return days


def test_no_data():
    stats = calculate_cycle_stats([], TODAY, cycles=6)

    assert stats.last_period_start is None
    assert stats.average_cycle_length is None
    assert stats.average_period_length is None
    assert stats.cycle_count == 0
    assert stats.period_count == 0


def test_single_completed_menstruation():
    stats = calculate_cycle_stats(period(date(2026, 12, 1), 5), TODAY, cycles=6)

    assert stats.last_period_start == date(2026, 12, 1)
    assert stats.average_cycle_length is None
    assert stats.cycle_count == 0
    assert stats.average_period_length == 5
    assert stats.period_count == 1


def test_one_skipped_day_stays_one_menstruation():
    days = [date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 4), date(2026, 12, 5)]

    assert group_into_menstruations(days) == [
        Menstruation(start=date(2026, 12, 1), end=date(2026, 12, 5))
    ]
    assert calculate_cycle_stats(days, TODAY, cycles=6).average_period_length == 5


def test_two_skipped_days_start_a_new_menstruation():
    days = [date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 5), date(2026, 12, 6)]

    assert group_into_menstruations(days) == [
        Menstruation(start=date(2026, 12, 1), end=date(2026, 12, 2)),
        Menstruation(start=date(2026, 12, 5), end=date(2026, 12, 6)),
    ]
    stats = calculate_cycle_stats(days, TODAY, cycles=6)
    assert stats.last_period_start == date(2026, 12, 5)
    assert stats.average_cycle_length == 4


def test_unsorted_and_duplicate_days():
    days = [date(2026, 12, 3), date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 1)]

    assert group_into_menstruations(days) == [
        Menstruation(start=date(2026, 12, 1), end=date(2026, 12, 3))
    ]


def test_outlier_does_not_distort_median():
    days = periods(date(2026, 4, 1), [28, 29, 56, 28, 30])

    stats = calculate_cycle_stats(days, TODAY, cycles=6)

    assert stats.average_cycle_length == 29  # the mean would be 34
    assert stats.cycle_count == 5


def test_even_count_median_rounds_half_up():
    days = periods(date(2026, 10, 1), [28, 29])

    assert calculate_cycle_stats(days, TODAY, cycles=6).average_cycle_length == 29


def test_ongoing_menstruation_is_left_out_of_period_length():
    days = period(date(2026, 11, 1), 4) + period(date(2026, 12, 15), 3)  # ends today

    stats = calculate_cycle_stats(days, TODAY, cycles=6)

    assert stats.last_period_start == date(2026, 12, 15)
    assert stats.average_period_length == 4
    assert stats.period_count == 1
    assert stats.average_cycle_length == 44
    assert stats.cycle_count == 1


def test_menstruation_ending_yesterday_counts_as_ongoing():
    days = period(date(2026, 11, 1), 4) + period(date(2026, 12, 14), 3)  # ends yesterday

    assert calculate_cycle_stats(days, TODAY, cycles=6).period_count == 1


def test_menstruation_ending_two_days_ago_is_complete():
    days = period(date(2026, 11, 1), 4) + period(date(2026, 12, 13), 3)  # ends 2 days ago

    stats = calculate_cycle_stats(days, TODAY, cycles=6)
    assert stats.period_count == 2
    assert stats.average_period_length == 4  # median of 4 and 3 = 3.5, rounded up


def test_cycles_limits_to_most_recent():
    days = periods(date(2026, 3, 1), [40, 40, 40, 28, 28], length=5)
    days += period(date(2026, 3, 1), 9)  # first period is longer

    stats = calculate_cycle_stats(days, TODAY, cycles=2)

    assert stats.average_cycle_length == 28
    assert stats.cycle_count == 2
    assert stats.average_period_length == 5
    assert stats.period_count == 2


def test_no_cycles_limit_uses_all():
    days = periods(date(2026, 3, 1), [40, 40, 40, 28, 28])

    stats = calculate_cycle_stats(days, TODAY, cycles=None)

    assert stats.average_cycle_length == 40
    assert stats.cycle_count == 5
    assert stats.period_count == 6


def test_days_after_today_are_ignored():
    days = period(date(2026, 12, 1), 5) + [date(2026, 12, 25)]

    stats = calculate_cycle_stats(days, TODAY, cycles=6)

    assert stats.last_period_start == date(2026, 12, 1)
    assert stats.cycle_count == 0
