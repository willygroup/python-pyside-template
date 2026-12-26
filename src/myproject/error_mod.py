# -*- coding: utf-8 -*-
class Error(Exception):
    """Base class for other exceptions"""

    def __init__(self, message: str = "An error occurred") -> None:
        self.message = message
        super().__init__(self.message)


class DataNotFound(Error):
    """Raised when the data not exists"""

    def __init__(self, message: str = "The data not exists") -> None:
        self.message = message
        super().__init__(self.message)


class CustomError(Exception):
    """Base custom exception class"""

    def __init__(self, message: str = "A custom error occurred") -> None:
        self.message = message
        super().__init__(self.message)


class DataError(Error):
    """Raised when the data is not valid"""

    def __init__(self, message: str = "The data is not valid") -> None:
        self.message = message
        super().__init__(self.message)


class ArgumentsError(Error):
    """Raised when the arguments are not valid"""

    def __init__(self, message: str = "The arguments are not valid") -> None:
        self.message = message
        super().__init__(self.message)


class OtherError(Error):
    """Raised when a generic error happens"""

    def __init__(self, message: str = "A generic error happened") -> None:
        self.message = message
        super().__init__(self.message)
