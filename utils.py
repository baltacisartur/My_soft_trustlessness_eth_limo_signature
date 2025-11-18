import json
import random
from typing import Optional
from settings import MAX_TIME, MIN_TIME


def read_json(path: str, encoding: Optional[str] = None) -> list | dict:
    return json.load(open(path, encoding=encoding))


def my_time_sleep():
    return random.uniform(MIN_TIME,MAX_TIME)


def read_private_keys_to_list():
    with open ('private_keys.txt', 'r', encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]
    return lines


def read_proxy_to_list():
    with open ('proxyes.txt', 'r', encoding='utf-8') as file:
        lines = [line.strip() for line in file if line.strip()]
    return lines


title_text = '''
# //  $$$$$$$\   $$$$$$\     $$$$$\  $$$$$$\  $$$$$$$\  $$$$$$\ $$\   $$\          $$$$$$\   $$$$$$\  $$$$$$$$\ $$$$$$$$\ 
# //  $$  __$$\ $$  __$$\    \__$$ |$$  __$$\ $$  __$$\ \_$$  _|$$$\  $$ |        $$  __$$\ $$  __$$\ $$  _____|\__$$  __|
# //  $$ |  $$ |$$ /  $$ |      $$ |$$ /  $$ |$$ |  $$ |  $$ |  $$$$\ $$ |        $$ /  \__|$$ /  $$ |$$ |         $$ |   
# //  $$$$$$$\ |$$ |  $$ |      $$ |$$$$$$$$ |$$$$$$$  |  $$ |  $$ $$\$$ |        \$$$$$$\  $$ |  $$ |$$$$$\       $$ |   
# //  $$  __$$\ $$ |  $$ |$$\   $$ |$$  __$$ |$$  __$$<   $$ |  $$ \$$$$ |         \____$$\ $$ |  $$ |$$  __|      $$ |   
# //  $$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |  $$ |  $$ |  $$ |\$$$ |        $$\   $$ |$$ |  $$ |$$ |         $$ |   
# //  $$$$$$$  | $$$$$$  |\$$$$$$  |$$ |  $$ |$$ |  $$ |$$$$$$\ $$ | \$$ |        \$$$$$$  | $$$$$$  |$$ |         $$ |   
# //  \_______/  \______/  \______/ \__|  \__|\__|  \__|\______|\__|  \__|$$$$$$\  \______/  \______/ \__|         \__|   
# //                                                                      \______|                                        
# '''