

import fnmatch
import logging

#УРОВЕНЬ ЛОГЕРА
def create_level_filter(level: str):
    target_level = level.upper()
    def level_filter(item: dict) -> bool:
        return item.get("level") == target_level
    return level_filter

#СТАТУС ЛОГЕРА
def create_status_filter(status_code: int):
    def status_filter(item: dict) -> bool:
        return item.get("status") == status_code
    return status_filter

#ПРОВЕРКА ОТКУДА ВЫЗВАН ЛОГЕР
def create_path_filter(path_pattern: str):
    def path_filter(item: dict) -> bool:
        return fnmatch.fnmatch(item.get("endpoint", ""), f"*{path_pattern}*")
    return path_filter

#СПИСОК ПРИМЕННЕНЫХ ФИЛЬТРОВ
def create_pipeline(filters: list):
    def pipeline(x):
        return all(f(x) for f in filters)
    return pipeline
            