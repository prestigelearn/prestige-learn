import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/prestige.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)