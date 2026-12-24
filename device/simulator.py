from device.registers import READY, ERROR, BUSY, COMPLETE, is_ready, is_busy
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

    def is_busy(self) -> bool:
        return is_busy(self._status)

    def start_operation(self) -> None:
        if not self.is_ready():
            raise RuntimeError("Device is not ready")

        self._status = BUSY

    def complete_operation(self) -> None:
        if not self.is_busy():
            raise RuntimeError("No operation in progress")

        self._status = READY | COMPLETE   