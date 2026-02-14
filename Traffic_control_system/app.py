from Signals.city_signal import citysignal
from Signals.highway_signal import HighwaySignal
from controller.controller import signal_controller
from app_logger import logger
logger.info("traffic simulation started")

controller=signal_controller()
# city_vehicle=int(input( "enter v1"))
# highway_vehicle=int(input("enter no of vehicle"))
citysignal=citysignal(120)
HighwaySignal=HighwaySignal(40)

controller.operate(citysignal)
controller.operate(HighwaySignal)

logger.info("simulation completed")

