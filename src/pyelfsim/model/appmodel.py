# src/pyelfsim/model/appmodel.py

from .singleton import SingletonMeta
from ..core.engine import CoreEngine
from ..logger import Logger

class AppModel(metaclass=SingletonMeta):
    def __init__(self):
        self.logger = Logger("AppModel")
        self.logger.info("Initializing Global AppModel (Singleton)...")

        self.engine = CoreEngine()

    def get_engine(self) -> CoreEngine:
        return self.engine