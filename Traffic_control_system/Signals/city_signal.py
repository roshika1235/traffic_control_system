from Signals.base_signal import  TrafficSignal
from app_logger import logger

from config import (
    CITY_HIGH_TRAFFIC_TIME,
    CITY_LOW_GREENTIME,
    CITY_LOW_TRAFFIC
)
class citysignal(TrafficSignal):
    def green_time(self):
        logger.info("calculate green time for the city signal")
        if self._vehicle_count<CITY_LOW_TRAFFIC:
            return CITY_LOW_GREENTIME
        return CITY_HIGH_TRAFFIC_TIME
    def signal_type(self):
        return "City signal"
    
