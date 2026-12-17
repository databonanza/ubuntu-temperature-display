import sys
import types
import unittest
from unittest.mock import Mock, patch

# Supply lightweight stand-ins for the Ubuntu-specific runtime dependencies.
defer = types.ModuleType("twisted.internet.defer")
defer.succeed = lambda value: ("succeeded", value)
sysstats = types.ModuleType("landscape.lib.sysstats")
sysstats.get_thermal_zones = lambda path: []
with patch.dict(sys.modules, {
    "twisted": types.ModuleType("twisted"),
    "twisted.internet": types.ModuleType("twisted.internet"),
    "twisted.internet.defer": defer,
    "landscape": types.ModuleType("landscape"),
    "landscape.lib": types.ModuleType("landscape.lib"),
    "landscape.lib.sysstats": sysstats,
}):
    import temperature


def zone(value, display):
    return types.SimpleNamespace(temperature_value=value, temperature=display)


class TemperatureTests(unittest.TestCase):
    def test_selects_hottest_and_converts(self):
        info = Mock()
        plugin = temperature.Temperature("/example")
        plugin.register(info)
        zones = [zone(20, "20°C"), zone(None, None), zone(30, "30°C")]
        with patch.object(temperature, "get_thermal_zones", return_value=zones) as get:
            self.assertEqual(plugin.run(), ("succeeded", None))
        get.assert_called_once_with("/example")
        self.assertEqual(info.add_header.call_args_list, [
            unittest.mock.call("Temperature in F", "86.00"),
            unittest.mock.call("Temperature in C", "30.00"),
        ])

    def test_no_readings(self):
        info = Mock()
        plugin = temperature.Temperature()
        plugin.register(info)
        with patch.object(temperature, "get_thermal_zones", return_value=[zone(None, None)]):
            plugin.run()
        info.add_header.assert_not_called()


if __name__ == "__main__":
    unittest.main()
