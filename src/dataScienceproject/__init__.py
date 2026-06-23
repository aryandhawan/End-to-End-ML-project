import os
import logging
import sys

logging_str="[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"

log_dir="logs"
log_filepath=os.path.join(log_dir, "logging.log")
os.makedirs(log_dir, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format=logging_str,

    handlers=[
        logging.FileHandler(log_filepath), # used for storing the logs
        logging.StreamHandler(sys.stdout) # used for showing the logs in the terminal
]
)

logger=logging.getLogger("dataScienceproject")