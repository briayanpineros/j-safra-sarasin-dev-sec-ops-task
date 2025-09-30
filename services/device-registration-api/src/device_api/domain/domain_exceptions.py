class DomainError(Exception):
    pass

class InvalidDeviceTypeError(DomainError):
    def __init__(self, device_type: str):
        super().__init__(f"Device type '{device_type}' is not supported")
        self.device_type = device_type
