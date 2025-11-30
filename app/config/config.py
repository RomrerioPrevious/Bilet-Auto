import logging
import json


logging.basicConfig(
    level=logging.INFO, filename="resources/logs.log", filemode="a",
    datefmt='%Y-%m-%d %H:%M:%S',
    format="%(asctime)s %(levelname)s | %(message)s",
    encoding="utf-8"
)

with open("config.json", "r") as f:
    CONFIG = json.load(f)
