import pathlib

import yaml

SHARED_ABSOLUTE_PATH = "/".join(str(pathlib.Path(__file__).resolve()).split("/")[:-3])
CURRENT_DIR = f"{SHARED_ABSOLUTE_PATH}/server/config"

def get_exception():
    with open(f"{CURRENT_DIR}/exception.yaml", "r") as yaml_file:
        return yaml.safe_load(yaml_file.read())
