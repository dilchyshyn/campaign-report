"""Показує проблемні години вихідної кампанії за даними з CSV."""
import csv
import statistics
import sys

DEFAULT_FILE = "data/case4_outbound_campaign_hourly.csv"
MAX_ABANDON_PCT = 3
MAX_TALK_DEVIATION = 0.40


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [
            {
                "hour": row["hour"],
                "abandon": float(row["abandon_rate_pct"]),
                "talk": float(row["avg_talk_time_sec"]),
                "attempts": row.get("attempts") or "немає даних",
                "connects": row.get("connects") or "немає даних",
            }
            for row in csv.DictReader(f)
        ]


def high_abandon(rows):
    return [r for r in rows if r["abandon"] > MAX_ABANDON_PCT]


def unusual_talk(rows, median):
    return [r for r in rows if abs(r["talk"] - median) > median * MAX_TALK_DEVIATION]


def calls(row):
    return f"набрано: {row['attempts']}, відповіли: {row['connects']}"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    try:
        rows = read_rows(path)
    except FileNotFoundError:
        sys.exit(f"Файл не знайдено: {path}")
    except KeyError as e:
        sys.exit(f"У CSV немає колонки {e}")
    except ValueError as e:
        sys.exit(f"Некоректне число в CSV: {e}")
    if not rows:
        sys.exit("CSV не містить даних")

    print(f"Години, де abandon_rate_pct > {MAX_ABANDON_PCT}:")
    for r in high_abandon(rows):
        print(f"  {r['hour']}  {r['abandon']}%  ({calls(r)})")

    median = statistics.median(r["talk"] for r in rows)
    print(f"\nГодини, де avg_talk_time_sec відхиляється від медіани ({median} с) більш ніж на 40%:")
    for r in unusual_talk(rows, median):
        print(f"  {r['hour']}  {r['talk']:.0f} с  ({(r['talk'] - median) / median:+.0%}; {calls(r)})")


if __name__ == "__main__":
    main()
