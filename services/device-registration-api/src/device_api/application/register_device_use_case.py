from device_api.domain.domain_value_objects import DeviceRegistrationInput
from device_api.domain.domain_exceptions import InvalidDeviceTypeError
from device_api.application.application_ports import DeviceRepositoryPort
from device_api.config.application_settings import settings


class RegisterDeviceUseCase:
    def __init__(self, repository: DeviceRepositoryPort):
        self.repository = repository
        self.allowed = set(settings.allowed_device_types)

    def execute(self, registration: DeviceRegistrationInput) -> None:
        if registration.deviceType not in self.allowed:
            raise InvalidDeviceTypeError(registration.deviceType)
        self.repository.add(registration.userKey, registration.deviceType)
