import os
import logging
import re
from logging.handlers import RotatingFileHandler


class TokenMaskingFormatter(logging.Formatter):
    def format(self, record):
        message = super().format(record)
        token_pattern = (
            r"(Bearer\s+)?([a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+)"
        )
        masked = re.sub(token_pattern, r"\1***MASKED***", message)
        return masked


LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "mcp.log")

LOG_LEVEL = os.environ.get("SAVIYNT_LOG_LEVEL", "INFO").upper()
LEVEL = getattr(logging, LOG_LEVEL, logging.INFO)

mask_formatter = TokenMaskingFormatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

file_handler = RotatingFileHandler(LOG_FILE, maxBytes=50 * 1024 * 1024, backupCount=30)
file_handler.setLevel(LEVEL)
file_handler.setFormatter(mask_formatter)

console_handler = logging.StreamHandler()
console_handler.setLevel(LEVEL)
console_handler.setFormatter(mask_formatter)

root_logger = logging.getLogger()
root_logger.setLevel(LEVEL)
root_logger.addHandler(file_handler)
root_logger.addHandler(console_handler)

logger = logging.getLogger("saviynt_mcp")
