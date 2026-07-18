# logger.py
"""
body for logger implementation
"""

import os
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


logging.getLogger('werkzeug').setLevel(logging.ERROR)
# ── Functions ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def create_logger(
    logging_time : str,
    logging_dir : Path
) -> (logging.getLogger(), str):
    """Create logger"""
    # make dir if doesn't exist
    os.makedirs(logging_dir, exist_ok=True)

    logger_file_path = logging_dir / f"website_{logging_time.replace(' ', '_').replace(':', '-')}.log"
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # file handler
    file_handler = RotatingFileHandler(
        logger_file_path
    )
    file_handler.setFormatter(formatter)

    # console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger, logger_file_path


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    pass
