from Signals.base_signal import TrafficSignal
from app_logger import logger

from config import (
    HIGHWAY_HIGH_TRAFFIC_TIME,
    HIGHWAY_LOW_GREENTIME,
    HIGHWAY_LOW_TRAFFIC
)
class HighwaySignal(TrafficSignal):
    def green_time(self):
        logger.info("calculating green time from highway signal")
        if self._vehicle_count< HIGHWAY_LOW_TRAFFIC:
            return HIGHWAY_LOW_GREENTIME
        return HIGHWAY_HIGH_TRAFFIC_TIME
    def signal_type(self):
        return "highway signal"
