import json
from pathlib import Path

from device_simulator.settings import BOOT_COUNTER_PATH

path = Path(__file__).parent / BOOT_COUNTER_PATH


def boot_counter():

    # wenn datei da ist, sonst mach ein dict
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"boot_counter": 0}

    # zähl hoch
    data["boot_counter"] += 1

    # überschreibe den wert im file und/oder kreiere es zugleich.
    with open(path, "w") as f:
        json.dump(data, f)

    return data["boot_counter"]


