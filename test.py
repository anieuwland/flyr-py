#!/usr/bin/env python3

import os
import sys
from io import BytesIO
from typing import Tuple, BinaryIO, List
from urllib.request import urlopen

import flyr
from flyr import FlyrThermogram
import numpy as np
from nptyping import Array
from flirimageextractor import FlirImageExtractor


def test():
    msg_attempting = "Attempting to unpack {}"
    msg_success = "\033[1;32mSUCCESS\033[0m unpacked thermal data from {} (greatest difference: {} °C)"
    msg_unequal = "\033[1;31mFAILURE\033[0m for {}: Different temperatures! Average difference: {} °C. Greatest difference: {} °C"
    msg_err_verif = "\033[1;31mFAILURE\033[0m for {} verifying thermal data"
    msg_err_unpack = "\033[1;31mFAILURE\033[0m on {} during unpacking"
    msg_err_other = "\033[1;31mFAILURE\033[0m on {} because {}"

    subjects = define_test_subjects()
    
    for subject in subjects:
        file_data, file_name = get_subject(subject)
        try:
            print(msg_attempting.format(file_name), end="\r")
            thermal = flyr.unpack(file_data)
            try:
                success, avg_diff, grt_diff = verify_thermal(subject, thermal)
                
                if success:
                    print(msg_success.format(file_name, grt_diff), end="\r")
                else:
                    print(msg_unequal.format(file_name, avg_diff, grt_diff), end="\r")
            except Exception as e:
                print(msg_err_verif.format(file_name), end="\r")
                print(e)
                
        except ValueError:
            print(msg_err_unpack.format(file_name), end="\r")
        except Exception as e:
            print(msg_err_other.format(file_name, e), end="\r")
            
        
        print()


def verify_thermal(
    url: str, thermogram: FlyrThermogram
) -> Tuple[bool, float]:
    file_name, file_path = formulate_file_paths(url)
    
    # Extract with FlirImageExtractor
    fie = FlirImageExtractor()
    fie.process_image(file_path)
    thermal_fie = fie.get_thermal_np()

    # Calculate differences
    thermal_flyr = thermogram.thermal
    count = thermal_flyr.shape[0] * thermal_flyr.shape[1]
    diffs = np.abs(thermal_flyr - thermal_fie)
    avg_diff = diffs.sum() / count
    
    return (
        np.all(diffs < 0.1)
        #and test_info(fie.meta, thermogram.camera_info)
        #and np.all(fie.thermal_np_raw == thermogram.raw_data)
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


def test_info(a, b) -> bool:
    try:
        assert abs(a['Emissivity'] - b['E'] < 0.01), "Emissivity different"
        assert abs(float(a['SubjectDistance'].split(" ", 1)[0]) - b['OD']) < 0.01, "Subject distance different"
        assert abs(float(a['AtmosphericTemperature'].split(" ", 1)[0]) - b['ATemp']) < 0.01, "Atmospheric temperature different"
        assert abs(float(a['ReflectedApparentTemperature'].split(" ", 1)[0]) - b['RTemp']) < 0.01, "Reflected apparent temperature different"
        assert abs(float(a['IRWindowTemperature'].split(" ", 1)[0]) - b['IRWTemp']) < 0.01, "IRWindowTemperature different"
        assert abs(a['IRWindowTransmission'] - b['IRT']) < 0.01, "IRWindowTemperature different"
        assert abs(float(a['RelativeHumidity'].split(" ", 1)[0]) - b['RH']) < 0.01, "Relative humidity different"
        assert abs(a['PlanckR1'] - b['PR1']) < 0.01, "PlanckR1 different"
        assert abs(a['PlanckB'] - b['PB']) < 0.01, "PlanckB different"
        assert abs(a['PlanckF'] - b['PF']) < 0.01, "PlanckF different"
        assert abs(a['PlanckO'] - b['PO']) < 0.01, "PlanckO different"
        assert abs(a['PlanckR2'] - b['PR2']) < 0.01, "PlanckR2 different"
        
        return True
    except AssertionError as e:
        #print(e)
        #from pprint import pprint
        #pprint(a)
        #pprint(b)
        #input("Continue?")
        
        return False
    except Exception:
        # Other errors are considered ok (for example key errors)
        return True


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
