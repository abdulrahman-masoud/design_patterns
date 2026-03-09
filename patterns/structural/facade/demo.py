"""Facade demo — Home Theater."""
import io
from models import DemoResult
from patterns.structural.facade.implementation import (
    Amplifier, DVDPlayer, Projector, TheaterLights, HomeTheaterFacade,
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    amp = Amplifier()
    dvd = DVDPlayer()
    projector = Projector()
    lights = TheaterLights()
    theater = HomeTheaterFacade(amp, dvd, projector, lights)

    steps.append("Call watch_movie() — one call coordinates the entire subsystem.")
    for line in theater.watch_movie("Raiders of the Lost Ark"):
        out.write(f"  {line}\n")

    out.write("\n")
    steps.append("Call end_movie() — cleanly shuts everything down.")
    for line in theater.end_movie():
        out.write(f"  {line}\n")

    return DemoResult(pattern_name="Facade", steps=steps, output=out.getvalue())
