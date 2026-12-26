This project's home is on [tangled](https://tangled.org/arthur.n.ieuw.land/flyr-py), with a mirror on [github](https://github.com/anieuwland/flyr-py).

# Flyr
![A picture of a FLIR thermogram, the embedded optical data and a Flyr render concatenated into one](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_intro.jpg)

[Flyr](https://tangled.org/arthur.n.ieuw.land/flyr-py) is a library for extracting thermal data from FLIR images written fully in Python.

Other solutions are wrappers around ExifTool to actually do the hard part of extracting the thermal data. Flyr is a reimplementation of the ExifTool's FLIR parser. Practically, this offers the following benefits:

* Faster decoding because no new process needs to be started and in-memory data does not need to be communicated to this other process
* More accurate, because Flyr uses all of the camera metadata to translate the raw values into Kelvin, while other projects have a certain set hardcoded. The differences are often about 0.1°C, but can be as high as 0.6°C.
* Easier and robust installation and deployment, because Flyr is completely installable from PyPI.
* Arguably simpler use: no need to create a superfluous extraction object; simply call `thermogram = flyr.unpack(flir_file_path)` and done
* Extra features (see feature section) such as different units, built-in rendering and adjustable thermal data.

## Installation

Flyr is installable from [PyPi](https://pypi.org/project/flyr/):

```bash
pip install flyr
```

## Latest changes
These changes appeared in v5.0.0 and v5.1.0. Also see the CHANGELOG.md for feature history.

- Exposed the EXIF ImageDescription field in CameraMetadata via `FlyrThermogram.camera_metadata.image_description`.
- Implemented an MSX correction algorithm to improve thermogram overlay over photos; enable via `FlyrThermogram::render_pil(msx_correction=True)` and `FlyrThermogram::picture_in_picture_pil(msx_correction=True)`. Employs phase correlation and otsu thresholding.
- Implemented histogram equalized rendering of thermograms, to enhance contrast; this a common way for FLIR thermograms to be rendered. Use via `FlyrThermogram.render(histogram_equalized=True)` and same for `render_pil`.
- Added getting the temperatures in degrees rankine, roemer, newton, delisle or reaumur just for fun; see `FlyrThermogram` for associated properties.

Previously, for v3.4.0 through v4.0.0:

- Phased out nptyping in favor of numpy's typing module for array annotation. Nothing was functionally changed; only type annotations.
- Exposed embedded measurements via `FlyrThermogram.measurements`. Specifically spot, ellipsis and area are tested for. Others such as line are expected to work too, but untested, due to lack of examples.
- Fixed measurement coordinate parsing: any coordinate over 255 was wrong.

## Upcoming features
These are features already implemented and merged into the master branch, but not released yet. Also see the CHANGELOG.md for feature history.

## Usage and features
### Different units
Thermal data is available in kelvin, celsius and fahrenheit.

```python
import flyr

flir_path = "thermograms/flir_c5_1.jpg"
thermogram = flyr.unpack(flir_path)

thermal = thermogram.kelvin  # As kelvin
thermal = thermogram.celsius  # As celsius
thermal = thermogram.fahrenheit  # As fahrenheit
```

### Export temperature data as float32 TIFF
Use `save_tiff` to write a single-channel float32 TIFF that preserves the full precision of the thermogram. All temperature units supported flyr are accepted. At the time of writing, those are `'kelvin'`, `'celsius'`, `'fahrenheit'`, `'rankine'`, `'reaumur'`, `'delisle'`, `'newton'`, and `'roemer'`.

```python
import flyr

flir_path = "thermograms/flir_c5_1.jpg"
thermogram = flyr.unpack(flir_path)

thermogram.save_tiff("output.tiff")                        # Kelvin (default)
thermogram.save_tiff("output_celsius.tiff", unit="celsius")
thermogram.save_tiff("output_fahrenheit.tiff", unit="fahrenheit")
```

### Export temperature data as 16-bit PNG in centikelvin
Use `save_png16` to write a 16-bit grayscale PNG where each pixel value is the temperature in centikelvin (K × 100). Values above 655.35 K (382 °C) are clipped to 65535.

```python
import flyr

thermogram = flyr.unpack("thermograms/flir_c5_1.jpg")
thermogram.save_png("output.png")
```

### Optical data can be read
![The optical photo embedded in the FLIR thermogram](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_optical.jpg)

To read the embedded photo, access either `optical` or `optical_pil` to respectively get a 3D numpy or Pillow Image object with the photo.

```python
import flyr

flir_path = "thermograms/flir_e5_2.jpg"
thermogram = flyr.unpack(flir_path)
optical_arr = thermogram.optical  # Also works
thermogram.optical_pil.save("optical.jpg")
```

### Built-in support for rendering
![Examples of different RGB renders of the same thermogram](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_render_example.png)

Flyr has built-in support to render thermal data to RGB images. It is possible to use the embedded palette or one of the provides [palettes](flyr/palettes). Normalization can be done by percentiles or absolute values.

```python
import flyr

flir_path = "thermograms/flir_e5_2.jpg"
thermogram = flyr.unpack(flir_path)
# render = thermogram.render()  # Use to get raw RGB array
render = thermogram.render_pil()  # Returns Pillow Image object
render.save(f"render-embedded.png")
```

```python
palettes = ["turbo", "cividis", "inferno", "grayscale", "hot"]
for p in palettes:
    # The below call returns a Pillow Image object.
    # A sibling method called `render` returns a numpy array.
    render = thermogram.render_pil(
        min_v=27.1,
        max_v=35.6,
        unit="celsius",
        palette=p,
    )
    render.save(f"render-{p}.png")
```

To render by percentiles, call as below. This approach is useful when it isn't known what temperature range to render.

```python
thermogram.render_pil(
    min_v=0.0,
    max_v=1.0,
    unit="percentiles",
    palette="copper",
).save(f"render-percentiles.png")
```

It's also possible to apply a palette only to a specific part of rendered image, highlighting it and leaving the rest grayscale. Just pass a boolean mask to the `mask` parameter.

```python
mask = thermogram.kelvin > thermogram.kelvin.mean()
thermogram.render_pil(color_mask=mask).save("render-masked.png")
```

Lastly, both `render` and `render_pil` support rendering using the color histogram equalized. FLIR commonly renders thermograms this way and it can help improving contrast in a render to better so objects. Be aware that this changes the apparant temperature of a pixel, so it is not reliable for analysis, only for improved viewing. For this reason it is disabled by default.

```python
thermogram.render(histogram_equalized=True)  # Also supported
thermogram.render_pil(histogram_equalized=False).save("render-original.jpg")
thermogram.render_pil(histogram_equalized=True).save("render-histogram-equalized.jpg")
```

### Edge emphasis for better delineation
![Example of five renders with and without edges emphasized](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_edge_emphasis.png)

If optical imagery is present, it can be used to detect edges and more sharply delinate them. Used the `edge_emphasis` parameter with a value between 0 and 1 to enable it. When a mask is applied, edges are only emphasized in the masked region.

```python
import flyr

thermogram = flyr.unpack("flir_e6_1.jpg")
thermogram.render_pil(edge_emphasis=0.0).save("render-no-edge-emphasis.png")
thermogram.render_pil(edge_emphasis=0.275).save("render-edge-emphasis.png")

mask = thermogram.kelvin > thermogram.kelvin.mean()
thermogram.render_pil(edge_emphasis=0.275, color_mask=mask).save("render-edge-emphasis-masked.png")
```

### Putting the Picture in the Picture
![Example of a render pictured in a photograph (Picture-in-Picture)](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_picture_in_picture_example.png)

Renders and optical imagery can also be combined according to the Picture-in-Picture mode.

```python
import flyr

thermogram = flyr.unpack("flir_e40_4.jpg")
thermogram.picture_in_picture_pil(render_opacity=0.8).save("pip.png")
```

![Example of a masked render pictured in a photograph (Picture-in-Picture)](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_picture_in_picture_mask_example.png)

Like the `render_pil` method, a `mask` parameter can be used to highlight a certain region of the image. There are two modes in which this mask can work: `"exclude"` and `"grayscale"`. In classical mode, the photograph is highlighted using a thermal mask of the region of interest. In the alternative mode, a thermal mask is applied to a grayscale render of the thermogram layered on top of the optical image.

```python
import flyr

thermogram = flyr.unpack('flir_one_pro_1.jpg')
mask = thermogram.kelvin > thermogram.kelvin.mean()
thermogram.picture_in_picture_pil(thermal_mask=mask, mask_mode="exclude").save("pip_exclude.png")
thermogram.picture_in_picture_pil(thermal_mask=mask, mask_mode="grayscale").save("pip_grayscale.png")
```

### Access embedded measurements

Measurements embedded in the thermogram can be accessed via the `measurements` member.

```python
import flyr

thermogram = flyr.unpack("flir_e50_3.jpg")
for m in thermogram.measurements:
    print(f"{m.tool} at {m.params} called {m.label}")

# Tool.SPOT at [115, 83] called Sp1
# Tool.SPOT at [104, 42] called Sp2
# Tool.SPOT at [113, 11] called Sp3
# Tool.SPOT at [102, 99] called Sp4
# Tool.SPOT at [88, 121] called Sp5
# Tool.SPOT at [116, 125] called Sp6
# Tool.SPOT at [137, 105] called Sp7
# Tool.SPOT at [154, 93] called Sp8
```

### Adjustable camera settings
![Examples of different RGB renders of the same thermogram](https://bitbucket.org/nimmerwoner/flyr/downloads/readme_render_emissivities.png)

It is possible to update the camera settings / parameters with which the thermal data is calculated. A typical value to adjust would be `emissivity`, but `object_distance`, `relative_humidity` and others are also configurable. See the parameters of [`FlyrThermogam.__raw_to_kelvin()`](https://bitbucket.org/nimmerwoner/flyr/src/90635d825bba132a99a240c511df892fab1f05bb/flyr/thermogram.py#lines-217) for which.

```python
import flyr

flir_path = "thermograms/flir_e5_2.jpg"
thermogram = flyr.unpack(flir_path)

emissivities = [0.6, 0.7, 0.8, 0.9, 1.0]
for e in emissivities:
    thermogram = thermogram.adjust_metadata(emissivity=e)
    # thermal = thermogram.celsius  # Access updated data as normal
    render = thermogram.render_pil(
        min_v=27.1,
        max_v=35.6,
        unit="celsius",
        palette="viridis",
    )
    render.save(f"render-{e}.png")
```

### Read from file, from file handle or binary stream
Call `flyr.unpack` on a filepath to receive a numpy array with the thermal data. Alternatively, first open the file in binary mode for reading and and pass the the file handle to `flyr.unpack`.

```python
import flyr
from pathlib import Path

# From file path (str or pathlib.Path)
flir_path = Path("thermograms/flir_e5_2.jpg")
thermogram = flyr.unpack(flir_path)
```

```python
# From file handle / binary stream
with open(flir_path, "rb") as flir_handle:  # In binary mode!
    thermogram = flyr.unpack(flir_handle)
```

## Access EXIF data
Some common EXIF metadata has been made easily accessible via `thermogram.camera_metadata`:

```python
import flyr

# From file path
flir_path = "thermograms/flir_e75_1.jpg"
thermogram = flyr.unpack(flir_path)
cm = thermogram.camera_metadata
print(cm.data)  # Raw EXIF data (dict)
print(cm.gps_data)  # Raw GPS data (dict)
print(cm.date_time)  # Parsed datetime object of when picture was taken (datetime)
print(cm.gps_altitude)  # (float)
print(cm.gps_image_direction)  # (float)
print(cm.gps_latitude)  # (float)
print(cm.gps_longitude)  # (float)
print(cm.gps_map_datum)  # (str)
print(cm.image_description)  # (str)
print(cm.make)  # (str)
print(cm.model)  # (str)
print(cm.software)  # (str)
print(cm.x_resolution)  # (float)
print(cm.y_resolution)  # (float)
```

The `data` and `gps_data` properties may also contain values not accessible via the handy properties mentioned above. The return values are always either the value itself or `None`, in case this EXIF data is not embedded in the file.

## Supported cameras
Currently this library has been tested with most FLIR camera's and you should be able to simple expect your thermogram to be parsed successfully. Check the thermograms folder for models that have been explicitly tested against.

In case you possess a camera that is not supported, do not hesitate to report an issue. Please submit sample thermograms along with it.

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change. Most help is currently needed supporting more models and testing against more pictures. Testing and developing for your own camera's images or FLIR Tools' samples is recommended.

## Acknowledgements
This code would not be possible without [ExifTool](https://exiftool.org/)'s efforts to [document](https://exiftool.org/TagNames/FLIR.html) the FLIR format. [tomas123](https://www.eevblog.com/forum/thermal-imaging/flir-e4-thermal-imaging-camera-teardown/msg342072/#msg342072)'s work is similarly important to mention. [Previous work](https://github.com/Nervengift/read_thermal.py) in Python must also be acknowledged for creating a workable solution.

## License
Flyr is licensed under The European Union Public License 1.2. The English version is included in the license file. Translations for all EU languages, each fully legally valid, can be found at the [EUPL](https://eupl.eu/) website.
