"""Metrics collector example.

Time-series data with range queries and aggregation. Falls back
gracefully if pandas isn't installed (the DataFrame export is optional).

Run: python main.py
"""

import math

from chronomap import ChronoMap


def main() -> None:
    metrics = ChronoMap(max_history=1000)

    # Simulate 24 hours of hourly CPU readings.
    for hour in range(24):
        cpu = 40 + 30 * math.sin(hour / 24 * 2 * math.pi) + (hour % 3)
        metrics.put("cpu_percent", round(cpu, 1), timestamp=hour * 3600)

    full_day = metrics.history("cpu_percent")
    print(f"Recorded {len(full_day)} readings over 24 hours")

    # Just the morning window.
    morning = metrics.get_range("cpu_percent", start_ts=0, end_ts=12 * 3600)
    print(f"Morning readings (0h-12h): {len(morning)}")

    # aggregate() only sees the *latest* value per key, not full history —
    # fine for "average across many keys right now", not for "average of
    # one key's history". For that, reduce over history() directly.
    day_average = sum(v for _, v in full_day) / len(full_day)
    print(f"24h average (from history()): {round(day_average, 2)}")

    peak_ts, peak_val = max(full_day, key=lambda pair: pair[1])
    print(f"Peak: {peak_val}% at hour {int(peak_ts // 3600)}")

    try:
        df = metrics.to_dataframe()
        print("\npandas is installed — full DataFrame export:")
        print(df.head())
    except ImportError:
        print(
            "\n(pandas not installed — skipping to_dataframe() export; "
            "pip install chronomap[pandas] to enable it)"
        )


if __name__ == "__main__":
    main()
