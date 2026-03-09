"""
Observer Pattern — core implementation.
Head First example: WeatherData & display boards.
"""

from abc import ABC, abstractmethod


# ── Interfaces ─────────────────────────────────────────────────────────────

class Subject(ABC):
    @abstractmethod
    def register_observer(self, observer: "Observer") -> None: ...

    @abstractmethod
    def remove_observer(self, observer: "Observer") -> None: ...

    @abstractmethod
    def notify_observers(self) -> None: ...


class Observer(ABC):
    @abstractmethod
    def update(self, temp: float, humidity: float, pressure: float) -> None: ...


class DisplayElement(ABC):
    @abstractmethod
    def display(self) -> str: ...


# ── Subject (WeatherData) ─────────────────────────────────────────────────

class WeatherData(Subject):
    def __init__(self):
        self._observers: list[Observer] = []
        self._temperature = 0.0
        self._humidity = 0.0
        self._pressure = 0.0

    def register_observer(self, observer: Observer) -> None:
        self._observers.append(observer)

    def remove_observer(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def notify_observers(self) -> None:
        for obs in self._observers:
            obs.update(self._temperature, self._humidity, self._pressure)

    def set_measurements(self, temp: float, humidity: float, pressure: float) -> None:
        self._temperature = temp
        self._humidity = humidity
        self._pressure = pressure
        self.notify_observers()


# ── Concrete Observers / Displays ─────────────────────────────────────────

class CurrentConditionsDisplay(Observer, DisplayElement):
    def __init__(self):
        self._temp = 0.0
        self._humidity = 0.0

    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._temp = temp
        self._humidity = humidity

    def display(self) -> str:
        return f"Current conditions: {self._temp}°C, {self._humidity}% humidity"


class StatisticsDisplay(Observer, DisplayElement):
    def __init__(self):
        self._readings: list[float] = []

    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._readings.append(temp)

    def display(self) -> str:
        if not self._readings:
            return "Statistics: no readings yet."
        avg = sum(self._readings) / len(self._readings)
        return (
            f"Statistics: min={min(self._readings)}°C  "
            f"avg={avg:.1f}°C  max={max(self._readings)}°C"
        )


class ForecastDisplay(Observer, DisplayElement):
    def __init__(self):
        self._current_pressure = 29.92
        self._last_pressure = 0.0

    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._last_pressure = self._current_pressure
        self._current_pressure = pressure

    def display(self) -> str:
        if self._current_pressure > self._last_pressure:
            return "Forecast: improving weather on the way! ☀️"
        elif self._current_pressure == self._last_pressure:
            return "Forecast: more of the same. 🌤️"
        else:
            return "Forecast: cooler, rainy weather ahead. 🌧️"
