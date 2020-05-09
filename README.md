# Foobar

Flyr is a library for extracting thermal data from FLIR images, fully written in and for Python.

## Installation

Currently, Flyr is not on Pypi yet. Install it by downloading `flyr.py` and putting it in your project director.

Flyr depends on two external packages, both installable through pip: `pip install nptyping pillow`. Pillow does the conversion from PNG file to an array, nptyping allows for high quality typing annotations.

## Usage
Open FLIR file in binary mode for reading and call `flyr.unpack`.

```python
import flyr

flir_path = "/path/to/FLIR9121.jpg"  
with open(flir_path, "rb") as flir_handle:  # in binary mode!
	thermal = flyr.unpack(flir_handle)  # returns numpy array
```

Alternatively, if you already have the file in memory as a `BytesIO`, you can directly call `flyr.unpack` on that byte stream.

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License
[MIT](https://choosealicense.com/licenses/mit/)