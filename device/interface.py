# Import Py tools for abstract classes creation
from abc import ABC, abstractmethod

# Created absrtact class for device interface to be implemented by all devices
class DeviceInterface(ABC):
# Mast support read status and pass because not implemented yet
    @abstractmethod
    def read_status(self) -> int:
        pass
# Mast support reset and pass because not implemented yet
    @abstractmethod
    def reset(self) -> None:
        pass
