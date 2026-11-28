import pathlib
from typing import Literal

import yaml

SHARED_ABSOLUTE_PATH = "/".join(str(pathlib.Path(__file__).resolve()).split("/")[:-3])
CURRENT_DIR = f"{SHARED_ABSOLUTE_PATH}/shared/file"

def get_config_path(type : Literal["shared", "server", "client"]):
    with open(f"{CURRENT_DIR}/file_path.yaml", "r") as yaml_file:
        path = yaml.safe_load(yaml_file.read())

    full_path = SHARED_ABSOLUTE_PATH + path[f"{type}-config-path"]
    
    with open(full_path, "r") as config_file:
        return yaml.safe_load(config_file.read())