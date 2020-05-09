#!/usr/bin/env python3

import os
from typing import Tuple, BinaryIO, List

import flyr

def test():
    subjects = define_test_subjects()
    
    for (url, camera) in subjects:
        file = download(subject)
        try:
            flyr.unpack(file)
            print("SUCCESSFULLY unpacked a {} thermogram".format(camera))
        except ValueError:
            print("FAILED parsing a {} thermogam".format(camera))
        except Exception:
            print("FAILED on a {} thermogram for unknown reason".format(camera))


def get_subject(url: str) -> Tuple[BinaryIO, str]:
    file = url # TODO
    if os.path.isfile(file):
        subject = load(file)
    else:
        subject = download(file)
        
    return subject


def load(url: str) -> Tuple[BinaryIO, str]:
    pass


def download(url: str) -> Tuple[BinaryIO, str]:
    pass

    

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
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_1.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_2.jpg",
        "https://bitbucket.org/nimmerwoner/flyr/downloads/flir_one_3.jpg",
    ]
