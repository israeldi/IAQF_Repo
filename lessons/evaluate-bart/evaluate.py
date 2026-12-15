"""Evaluate archived credit-spread levels and movements without fitting a model."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

DEFAULT_PREDICTIONS = Path(__file__).resolve().parents[2] / "PRED_TEST_BART.csv"


def read_predictions(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        required = {"TIME", "REAL_TEST", "PRED_TEST"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Expected TIME, REAL_TEST, and PRED_TEST CSV columns.")

        observations = []
        for row in reader:
            try:
                when = date.fromisoformat(row["TIME"])
                observed = Decimal(row["REAL_TEST"])
                forecast = Decimal(row["PRED_TEST"])
            except (TypeError, ValueError, InvalidOperation) as error:
                raise ValueError(f"Invalid date or spread on CSV line {reader.line_num}.") from error
            if not observed.is_finite() or not forecast.is_finite():
                raise ValueError(f"Expected finite spreads on CSV line {reader.line_num}.")
            if observations and when <= observations[-1][0]:
                raise ValueError(f"Dates must increase strictly on CSV line {reader.line_num}.")
            observations.append((when, observed, forecast))

    if len(observations) < 2:
        raise ValueError("At least two observed and forecast rows are required.")
    return observations


def evaluate(observations):
    level_error = Decimal(0)
    previous_value_error = Decimal(0)
    direction_matches = 0
    no_rise_matches = 0

    for previous, current in zip(observations, observations[1:]):
        _, previous_observed, previous_forecast = previous
        _, observed, forecast = current
        level_error += abs(forecast - observed)
        previous_value_error += abs(previous_observed - observed)
        observed_rise = observed > previous_observed
        forecast_rise = forecast > previous_forecast
        direction_matches += observed_rise == forecast_rise
        no_rise_matches += not observed_rise

    comparisons = len(observations) - 1
    return (
        comparisons,
        level_error / comparisons,
        previous_value_error / comparisons,
        direction_matches,
        no_rise_matches,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=DEFAULT_PREDICTIONS)
    args = parser.parse_args()
    try:
        observations = read_predictions(args.csv)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")

    count, forecast_mae, previous_mae, direction_matches, no_rise_matches = evaluate(observations)
    print(f"{len(observations):,} rows, {count:,} consecutive comparisons")
    print(f"Saved BART level MAE: {forecast_mae:.6f}")
    print(f"Previous observed level MAE: {previous_mae:.6f}")
    print(f"Saved BART direction: {direction_matches:,}/{count:,} ({direction_matches / count:.1%})")
    print(f"Always no rise: {no_rise_matches:,}/{count:,} ({no_rise_matches / count:.1%})")


if __name__ == "__main__":
    main()
