# Ubuntu Temperature Display

A small Ubuntu Landscape sysinfo extension that displays the hottest available
thermal zone in Celsius and Fahrenheit.

## Files

- `temperature.py` implements the Landscape sysinfo plugin.
- `test_temperature.py` tests the selection and conversion logic with mocked dependencies.

## Usage

The module requires Ubuntu's Landscape Python packages and Twisted. It is intended
for environments where Landscape exposes `landscape.lib.sysstats.get_thermal_zones`
and the sysinfo plugin interface. Compatibility depends on your installed version.

To try it, back up the existing Landscape sysinfo temperature module before making
any changes. The original gist targets
`/usr/lib/python3/dist-packages/landscape/sysinfo/temperature.py`.
This is a system-managed file and package updates may overwrite it. Review the
module and verify compatibility on your system before replacing it.

The plugin registers with a sysinfo object and adds two headers when a thermal
zone is available. Systems without readable thermal zones receive no headers.

## Tests

Run `python -m unittest discover -v` from the repository root. The tests stub
Landscape and Twisted, so they can run without those packages installed.

## Origin

Adapted from [databonanza's temperature.py gist](https://gist.github.com/databonanza/1a421853c09395c25b605109cdc893b8).
