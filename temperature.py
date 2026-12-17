"""Landscape sysinfo temperature display for Ubuntu."""
from twisted.internet.defer import succeed

from landscape.lib.sysstats import get_thermal_zones


class Temperature:
    """Add the hottest available thermal zone to sysinfo headers."""

    def __init__(self, thermal_zone_path=None):
        self._thermal_zone_path = thermal_zone_path

    def register(self, sysinfo):
        self._sysinfo = sysinfo

    def run(self):
        hottest = None
        for zone in get_thermal_zones(self._thermal_zone_path):
            if zone.temperature_value is not None and (
                hottest is None or zone.temperature_value > hottest.temperature_value
            ):
                hottest = zone

        if hottest is not None and hottest.temperature is not None:
            # Landscape formats the temperature as a number followed by °C.
            celsius = float(hottest.temperature[:-2])
            fahrenheit = celsius * 9 / 5 + 32
            self._sysinfo.add_header("Temperature in F", f"{fahrenheit:.2f}")
            self._sysinfo.add_header("Temperature in C", f"{celsius:.2f}")
        return succeed(None)
