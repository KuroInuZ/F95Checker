import os
import shutil
from datetime import datetime
from pathlib import Path

def get_renpy_saves():
    renpy_path = Path(os.getenv('APPDATA')) / 'RenPy'
    return {game.name: game for game in renpy_path.iterdir() if game.is_dir()}

def get_unity_saves():
    unity_path = Path(os.getenv('APPDATA')).parent / 'LocalLow'
    saves = {}
    for company in unity_path.iterdir():
        if company.is_dir():
            for game in company.iterdir():
                if game.is_dir():
                    saves[f"{company.name}/{game.name}"] = game
    return saves

def backup_save(game_name, source_path, backup_root):
    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    backup_path = backup_root / f"{game_name}_{timestamp}"
    shutil.copytree(source_path, backup_path)
    return backup_path
