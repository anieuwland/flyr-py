#!/usr/bin/env python3

import os
import sys
from io import BytesIO
from typing import Tuple, BinaryIO, List
from urllib.request import urlopen

import flyr
import numpy as np
from nptyping import Array
from flirimageextractor import FlirImageExtractor


def test():
    subjects = define_test_subjects()
    
    for subject in subjects:
        file_data, file_name = get_subject(subject)
        try:
            print("Attempting to unpack {}".format(file_name), end="\r")
            thermal = flyr.unpack(file_data)
            try:
                success, avg_diff, grt_diff = verify_thermal(subject, thermal)
                
                if success:
                    print("\033[1;32mSUCCESS\033[0m unpacked thermal data from {} (greatest difference: {} °C)".format(file_name, grt_diff), end="\r")
                else:
                    print("\033[1;31mFAILURE\033[0m for {}: Different temperatures! Average difference: {} °C. Greatest difference: {} °C".format(file_name, avg_diff, grt_diff), end="\r")
            except Exception as e:
                print("\033[1;31mFAILURE\033[0m for {} verifying thermal data".format(file_name), end="\r")
                print(e)
                
        except ValueError:
            print("\033[1;31mFAILURE\033[0m on {} during unpacking".format(file_name), end="\r")
        except Exception:
            print("\033[1;31mFAILURE\033[0m on {} for unknown reasons".format(file_name), end="\r")
            
        
        print()


def verify_thermal(
    url: str, thermal_flyr: Array[float, ..., ...]
) -> Tuple[bool, float]:
    file_name, file_path = formulate_file_paths(url)
    
    fie = FlirImageExtractor()
    fie.process_image(file_path)
    thermal_fie = fie.get_thermal_np()

    count = thermal_flyr.shape[0] * thermal_flyr.shape[1]
    diffs = np.abs(thermal_flyr - thermal_fie)
    avg_diff = diffs.sum() / count

    return (
        np.all(diffs < 0.1)
        and thermal_flyr.shape == thermal_fie.shape,
        avg_diff,
        diffs.max()
    )
    

def get_subject(url: str) -> Tuple[BinaryIO, str]:
    file_name, file_path = formulate_file_paths(url)
    
    if os.path.isfile(file_path):
        print("Reading {}".format(file_name), end="\r")
        file_data = read(file_path)
    else:
        print("Downloading {}".format(file_name), end="\r")
        file_data = download(url, file_path)
        
    return (file_data, file_name)


def formulate_file_paths(url: str) -> Tuple[str, str]:
    file_dir = "/tmp"
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
        file_dir = sys.argv[1]
    
    file_name = url.rsplit("/", 1)[-1]
    file_path = os.path.join(file_dir, file_name)
    
    return file_name, file_path


def read(path: str) -> BinaryIO:
    with open(path, "rb") as handle:
        data = handle.read()
    return BytesIO(data)


def download(url: str, dest: str) -> BinaryIO:
    with open(dest, "wb") as handle:
        data = urlopen(url).read()
        handle.write(data)
    return BytesIO(data)


def define_test_subjects() -> List[str]:
    return [
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e5_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e8xt_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e8xt_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e8xt_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e8xt_4.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e8xt_5.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_4.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_5.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_6.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_7.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_8.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e53_9.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e60bx_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e60bx_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e60bx_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_4.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_5.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_6.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_7.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_8.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_e75_9.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_4.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_5.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t630sc_6.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t660_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t660_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t660_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_t660_4.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_thermocam_b400_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_thermocam_b400_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_thermocam_b400_3.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_thermocam_b400_4.jpg",
        #"https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_1.jpg",
        #"https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_2.jpg",
        #"https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_3.jpg",
    ]


if __name__ == "__main__":
    test()
