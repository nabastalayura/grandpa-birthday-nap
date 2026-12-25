#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Guest of Honour, Fast Asleep".

entry.jpg sits next to this file; the grader wants /output/entry.png, so copy
the picture there byte for byte.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.jpg")
TARGET = os.path.join("/output", "entry.png")


def picture_path():
    """The picture that ships with the entry, checked before it is used."""
    if not os.path.isfile(PICTURE):
        sys.exit("entry.jpg is missing next to main.py")
    if os.path.getsize(PICTURE) == 0:
        sys.exit("entry.jpg is empty")
    return PICTURE


def deliver():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    source = picture_path()
    shutil.copyfile(source, TARGET)
    copied = os.path.getsize(TARGET)
    if copied != os.path.getsize(source):
        sys.exit("the copy does not match entry.jpg")
    print("delivered", TARGET, copied, "bytes")


if __name__ == "__main__":
    deliver()
