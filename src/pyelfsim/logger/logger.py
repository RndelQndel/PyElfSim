# src/PyElfSim/logger/logger.py

import os
import logging
from logging.handlers import RotatingFileHandler
from ..model.singleton import SingletonMeta

class Logger(metaclass=SingletonMeta):
    def __init__(self, 
                 name: str = "PyElfSim", 
                 log_dir: str = "./logs", 
                 stream_level: int = logging.INFO,
                 file_level: int = logging.DEBUG
                 ):
        
        self.logger = logging.getLogger(name)
        self.logger.setLevel(min(stream_level, file_level))

        format_str = '[%(asctime)s][%(filename)s][%(levelname)s] - %(message)s'
        formatter = logging.Formatter(format_str)

        if not self.logger.hasHandlers():
            ch = logging.StreamHandler()
            ch.setLevel(stream_level)
            ch.setFormatter(formatter)
            self.logger.addHandler(ch)

            try:
                os.makedirs(log_dir, exist_ok=True)
            except OSError as e:
                print(f"Error creating log directory: {e}")

            log_filename = os.path.join(log_dir, f"{name}.log")
            
            fh = RotatingFileHandler(
                filename=log_filename,
                maxBytes=10 * 1024 * 1024,
                backupCount=5,
                encoding='utf-8'
            )
            fh.setLevel(file_level)
            fh.setFormatter(formatter)
            self.logger.addHandler(fh)

    def debug(self, message: str, *args):
        self.logger.debug(message, *args, stacklevel=2)

    def info(self, message: str, *args):
        self.logger.info(message, *args, stacklevel=2)

    def warning(self, message: str, *args):
        self.logger.warning(message, *args, stacklevel=2)

    def error(self, message: str, *args):
        self.logger.error(message, *args, stack_info=True, stacklevel=2)

    def critical(self, message: str, *args):
        self.logger.critical(message, *args, stack_info=True, stacklevel=2)