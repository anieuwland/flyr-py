from flyr.dtypes import MaskArray

import numpy as np
from PIL import Image


def apply_mask_pil(image: Image.Image, mask: MaskArray):
    array_image = np.asarray(image)
    masked_image = apply_mask(array_image, mask).filled(0)
    return Image.fromarray(masked_image)


def apply_mask(image, mask: MaskArray):
    return np.ma.masked_array(image, np.invert(mask))
