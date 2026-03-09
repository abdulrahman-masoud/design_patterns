"""
Observer Pattern — demo (WeatherStation).
"""

import io
from models import DemoResult
from patterns.behavioral.observer.implementation import (
    WeatherData, CurrentConditionsDisplay,
    StatisticsDisplay, ForecastDisplay,
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log(line: str):
        out.write(line + "\n")

    steps.append("Create a WeatherData subject and three display observers.")
    weather = WeatherData()
    current_display = CurrentConditionsDisplay()
    stats_display = StatisticsDisplay()
    forecast_display = ForecastDisplay()

    steps.append("Register all three displays as observers.")
    weather.register_observer(current_display)
    weather.register_observer(stats_display)
    weather.register_observer(forecast_display)

    steps.append("Push first measurement update — all observers notified automatically.")
    weather.set_measurements(25.0, 65.0, 30.4)
    log("--- After measurement 1 (25°C, 65%, 30.4hPa) ---")
    log(current_display.display())
    log(stats_display.display())
    log(forecast_display.display())
    log("")

    steps.append("Push second measurement update.")
    weather.set_measurements(28.5, 70.0, 29.2)
    log("--- After measurement 2 (28.5°C, 70%, 29.2hPa) ---")
    log(current_display.display())
    log(stats_display.display())
    log(forecast_display.display())
    log("")

    steps.append("Deregister CurrentConditionsDisplay — it stops receiving updates.")
    weather.remove_observer(current_display)
    weather.set_measurements(20.0, 55.0, 28.9)
    log("--- After measurement 3 (20°C, 55%, 28.9hPa) — current display removed ---")
    log(current_display.display())   # Shows stale data
    log(stats_display.display())
    log(forecast_display.display())

    return DemoResult(
        pattern_name="Observer",
        steps=steps,
        output=out.getvalue(),
    )
