Flyr ChangeLog
==============

## 1.0.0 - unreleased
- Corrected rendering to non-grayscale
- Added palettes: civids, copper, gist\_earth, gist\_rainbow, hot, inferno,
  magma, ocean, plasma, rainbow, terrain, turbo, viridis
- Bumped to 1.0.0, because while not feature complete (more cameras to
  support, better error handling), it is in a good usable state.

## [0.4.6] - 2020-08-09
- Extracting the embedded image (or optical data as opposed to thermal data) is
  now supported as well.
- The FlyrThermogram objects sport a render() convenience function that renders
  the thermal data to a palette for a certain normalization.
- Fixed bug where Flyr got into endless loop unpacking certain files.
- No hard coded constants are used anymore for converting raw values into
  kelvin. Typically, the conversion differs only by about 0.1°C, sometimes
  less. However, the difference can also be as high as 0.6°C.
