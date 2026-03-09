"""
Command Pattern — core implementation.
Head First example: Home Automation Remote Control.
"""

from abc import ABC, abstractmethod


# ── Command interface ──────────────────────────────────────────────────────

class Command(ABC):
    @abstractmethod
    def execute(self) -> str: ...

    @abstractmethod
    def undo(self) -> str: ...


# ── Receivers ─────────────────────────────────────────────────────────────

class Light:
    def __init__(self, room: str):
        self.room = room
        self._on = False

    def on(self) -> str:
        self._on = True
        return f"{self.room} light is ON 💡"

    def off(self) -> str:
        self._on = False
        return f"{self.room} light is OFF 🌑"


class Stereo:
    def __init__(self):
        self._on = False

    def on(self) -> str:
        self._on = True
        return "Stereo is ON 🔊"

    def off(self) -> str:
        self._on = False
        return "Stereo is OFF 🔇"

    def set_cd(self) -> str:
        return "Stereo playing CD 💿"

    def set_volume(self, level: int) -> str:
        return f"Stereo volume set to {level}"


# ── Concrete commands ──────────────────────────────────────────────────────

class LightOnCommand(Command):
    def __init__(self, light: Light):
        self._light = light

    def execute(self) -> str:
        return self._light.on()

    def undo(self) -> str:
        return self._light.off()


class LightOffCommand(Command):
    def __init__(self, light: Light):
        self._light = light

    def execute(self) -> str:
        return self._light.off()

    def undo(self) -> str:
        return self._light.on()


class StereoOnWithCDCommand(Command):
    def __init__(self, stereo: Stereo):
        self._stereo = stereo

    def execute(self) -> str:
        lines = [
            self._stereo.on(),
            self._stereo.set_cd(),
            self._stereo.set_volume(11),
        ]
        return "\n".join(lines)

    def undo(self) -> str:
        return self._stereo.off()


class NoCommand(Command):
    """Null Object — default for unset slots."""
    def execute(self) -> str:
        return "(no command assigned)"

    def undo(self) -> str:
        return "(no command to undo)"


# ── Invoker ────────────────────────────────────────────────────────────────

class SimpleRemoteControl:
    """A 7-slot remote with on/off buttons and one undo slot."""

    SLOTS = 7

    def __init__(self):
        no_op = NoCommand()
        self._on_commands: list[Command] = [no_op] * self.SLOTS
        self._off_commands: list[Command] = [no_op] * self.SLOTS
        self._last_command: Command = no_op

    def set_command(self, slot: int, on_cmd: Command, off_cmd: Command) -> None:
        self._on_commands[slot] = on_cmd
        self._off_commands[slot] = off_cmd

    def press_on(self, slot: int) -> str:
        result = self._on_commands[slot].execute()
        self._last_command = self._on_commands[slot]
        return result

    def press_off(self, slot: int) -> str:
        result = self._off_commands[slot].execute()
        self._last_command = self._off_commands[slot]
        return result

    def press_undo(self) -> str:
        return self._last_command.undo()
