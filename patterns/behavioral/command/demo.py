"""Command Pattern demo — remote control."""

import io
from models import DemoResult
from patterns.behavioral.command.implementation import (
    SimpleRemoteControl, Light, Stereo,
    LightOnCommand, LightOffCommand, StereoOnWithCDCommand,
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log(line: str):
        out.write(line + "\n")

    steps.append("Create receivers: living room light and stereo.")
    living_light = Light("Living Room")
    stereo = Stereo()
    remote = SimpleRemoteControl()

    steps.append("Assign commands to remote slots 0 and 1.")
    remote.set_command(0, LightOnCommand(living_light), LightOffCommand(living_light))
    remote.set_command(1, StereoOnWithCDCommand(stereo), LightOffCommand(living_light))

    steps.append("Press ON for slot 0 (light on), then slot 1 (stereo on).")
    log(remote.press_on(0))
    log(remote.press_on(1))

    steps.append("Press OFF for slot 0 (light off).")
    log(remote.press_off(0))

    steps.append("Press UNDO to reverse the last command (light back on).")
    log(f"Undo → {remote.press_undo()}")

    return DemoResult(
        pattern_name="Command",
        steps=steps,
        output=out.getvalue(),
    )
