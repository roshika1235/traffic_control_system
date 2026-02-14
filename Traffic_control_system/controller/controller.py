from app_logger import logger

class signal_controller:
    def operate(self,signal):
        logger.info(f"signalcontroller started for {signal.signal_type()}")
        time=signal.green_time()
        logger.info(f"{signal.signal_type()} ---> Green for {time} seconds")
        logger.info("SignalController operation completed")