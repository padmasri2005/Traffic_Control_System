from signals.base_signal import TrafficSignal
from app_logger import logger

from config import(
    HIGHWAY_HIGH_TRAFFIC_TIME,
    HIGHWAY_LOW_TRAFFIC_LIMIT,
    HIGHWAY_LOW_GREEN_TIME
)
class HighwaySignal(TrafficSignal):
    def green_time(self)->int:
        '''
        Docstring for green_time

        :return: Green Time
        :rtype: int
        '''
        logger.info("Calculating green time for the highway signal")
        if self._vehicle_count < HIGHWAY_LOW_TRAFFIC_LIMIT:
            return HIGHWAY_LOW_GREEN_TIME
        return HIGHWAY_HIGH_TRAFFIC_TIME
    def signal_type(self)->str:
        '''
        Docstring for signal_type
        
        :return: Type of Signal
        :rtype: str
        '''
        return "Highway Signal"
