# allows me to create a personal m,essage and http status code to the error
class day_12exception(Exception):
    """Base exception for the day_12app error."""
    def __init__(self, message: str, status: int = 400): # constructors with 2 parameters
        self.message = message
        self.status = status
        super().__init__(message)

#exception class inherits from pythons in built exception class