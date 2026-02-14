from abc import ABC,abstractmethod
from app_logger import logger

class TrafficSignal(ABC):
    def __init__(self,vehicle_count: int)-> None:
        '''
        Docstring for __init__

        :param vehicle_count: Count of Vehicles
        :return: None
        '''
        self._vehicle_count = vehicle_count
        logger.info(f"Traffic Signal created with vehcile count = {self._vehicle_count}")

    @abstractmethod
    def green_time(self):
        pass
    @abstractmethod
    def signal_type(self):
        pass
    
