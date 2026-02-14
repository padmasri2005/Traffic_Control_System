from signals.city_signal import CitySignal
from signals.highway_signal import HighwaySignal
from controller.controller import SignalController 
from app_logger import logger

logger.info("Traffic Simulation Started")

controller = SignalController()

city_vehicle:int = int(input("Enter number of vehicle for city : "))
highway_vehicle:int = int(input("Enter number of vehicle for highway : "))

citySignal: int = CitySignal(city_vehicle)
highwaySignal:int = HighwaySignal(highway_vehicle)

controller.operate(citySignal)
controller.operate(highwaySignal)

logger.info("Simulation completed")
