import os
import logging
from datetime import datetime

# pylint: disable=broad-except


class Logger:
    def __init__(self, module):
        self.module = module
        log_level = os.environ.get("LIGHTPHE_LOG_LEVEL", str(logging.INFO))
        try:
            self.log_level = int(log_level)
        except Exception as err:
            self.dump_log(
                f"Exception while parsing $LIGHTPHE_LOG_LEVEL."
                f"Expected int but it is {log_level} ({str(err)})"
            )
            self.log_level = logging.INFO

    def info(self, message):
        pass

    def debug(self, message):
        pass

    def warn(self, message):
        pass

    def error(self, message):
        pass

    def critical(self, message):
        pass

    def dump_log(self, message):
        pass
