from device.registers import READY, ERROR, is_ready
from device.interface import DeviceInterface

class DeviceSimulator(DeviceInterface):

    def __init__(self):
        self._status = READY

    def read_status(self) -> int:
        return self._status

    def is_ready(self) -> bool:
        return is_ready(self._status)

    def reset(self) -> None:
        self._status = READY
    
    # Error simulation method to set the device status to ERROR
    def simulate_error(self) -> None:
        self._status = ERROR