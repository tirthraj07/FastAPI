from loguru import logger
import os

from src.app.config.app_config import app_config


DEFAULT_LOGGER_CONFIG = {
    "level": "INFO",
    "log_to_file": False,
    "log_file_path": os.path.join("logs", "app.log"),
    "rotation": "10 MB",
    "retention": "10 days",
    "compression": "zip",
}


def configure_logger():
    logger.remove()  # remove default handler

    logger_config = {**DEFAULT_LOGGER_CONFIG, **app_config.get("logger", {})}

    # Console Logging (always enabled)
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level=logger_config["level"],
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
        colorize=True,
    )

    # File Logging (if enabled)
    if logger_config["log_to_file"]:
        log_file_path = os.path.abspath(logger_config["log_file_path"])
        os.makedirs(os.path.dirname(log_file_path), exist_ok=True)
        logger.add(
            sink=log_file_path,
            level=logger_config["level"],
            rotation=logger_config["rotation"],
            retention=logger_config["retention"],
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
            compression=logger_config["compression"],
        )

    return logger
