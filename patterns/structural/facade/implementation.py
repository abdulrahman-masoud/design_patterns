"""
Facade Pattern — core implementation.
Head First example: Home Theater System.
"""


class Amplifier:
    def on(self) -> str: return "Amplifier on 🔌"
    def off(self) -> str: return "Amplifier off"
    def set_surround_sound(self) -> str: return "Amplifier set to surround sound"
    def set_volume(self, level: int) -> str: return f"Amplifier volume → {level}"


class DVDPlayer:
    def on(self) -> str: return "DVD Player on 📀"
    def off(self) -> str: return "DVD Player off"
    def play(self, movie: str) -> str: return f'DVD Player playing "{movie}"'
    def stop(self) -> str: return "DVD Player stopped"
    def eject(self) -> str: return "DVD Player ejected"


class Projector:
    def on(self) -> str: return "Projector on 📽️"
    def off(self) -> str: return "Projector off"
    def wide_screen_mode(self) -> str: return "Projector in widescreen mode (16x9)"


class TheaterLights:
    def dim(self, level: int) -> str: return f"Theater Ceiling Lights dimming to {level}%"
    def on(self) -> str: return "Theater Ceiling Lights on"


class StreamingPlayer:
    def on(self) -> str: return "Streaming Player on ▶️"
    def off(self) -> str: return "Streaming Player off"
    def play(self, movie: str) -> str: return f'Streaming "{movie}"'


# ── Facade ─────────────────────────────────────────────────────────────────

class HomeTheaterFacade:
    """
    Simplifies the complex home theater subsystem into two easy calls:
    watch_movie() and end_movie().
    """

    def __init__(
        self,
        amp: Amplifier,
        dvd: DVDPlayer,
        projector: Projector,
        lights: TheaterLights,
    ):
        self._amp = amp
        self._dvd = dvd
        self._projector = projector
        self._lights = lights

    def watch_movie(self, movie: str) -> list[str]:
        steps = ["Get ready to watch a movie! 🍿"]
        steps.append(self._lights.dim(10))
        steps.append(self._projector.on())
        steps.append(self._projector.wide_screen_mode())
        steps.append(self._amp.on())
        steps.append(self._amp.set_surround_sound())
        steps.append(self._amp.set_volume(5))
        steps.append(self._dvd.on())
        steps.append(self._dvd.play(movie))
        return steps

    def end_movie(self) -> list[str]:
        steps = ["Shutting movie theater down..."]
        steps.append(self._lights.on())
        steps.append(self._projector.off())
        steps.append(self._amp.off())
        steps.append(self._dvd.stop())
        steps.append(self._dvd.eject())
        steps.append(self._dvd.off())
        return steps
