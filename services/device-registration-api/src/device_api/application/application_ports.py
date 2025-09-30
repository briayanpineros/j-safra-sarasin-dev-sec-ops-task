from abc import ABC, abstractmethod
from device_api.domain.domain_entities import DeviceEntity


class DeviceRepositoryPort(ABC):
    @abstractmethod
    def add(self, user_key: str, device_type: str) -> DeviceEntity: ...
