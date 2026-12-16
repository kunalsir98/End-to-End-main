import yaml
import os 
import joblib
from ensure import ensure_annotations
from pathlib import Path 
from box import ConfigBox
from box.exceptions import BoxValueError
from src.datascience import logger
import json 
from typing import Any

@ensure_annotations 
def read_yaml(path_to_yaml:Path)->ConfigBox:
    try:
        with open(path_to_yaml) as yaml_file:
            content=yaml.safe_load(yaml_file)


            if content is None:
                raise ValueError('YAML file is empty')

            logger.info(f'YAML file:{path_to_yaml} loaded successfully')

            return ConfigBox(content)
        
    except Exception:
        raise 


@ensure_annotations
def create_directories(path_to_diectories:list,verbose=True):
    for path in path_to_diectories:
        os.makedirs(path,exist_ok=True)
        if verbose:
            logger.info(f'created directory at:{path}')


@ensure_annotations
def save_json(path:Path,data:dict):
     with open(path,'w') as f:
         json.dump(data,f,indent=4)

     logger.info(f'json file saved at :{path}')

@ensure_annotations
def load_json(path:Path)->ConfigBox:
    with open(path) as f:
     content=json.load(f)
     
     logger.info(f'json file loaded {path}')

     return ConfigBox(content)


@ensure_annotations
def save_bin(data:Any,path:Path):
    joblib.dump(value=data,filename=path)
    logger.info(f'binary file saved at :{path}')


@ensure_annotations
def load_bin(path:Path)->Any:
    data=joblib.load(path)
    logger.info(f'binary file loaded from:{path}')
    return data



          
         

