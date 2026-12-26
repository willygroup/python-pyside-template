from myproject.error_mod import DataError


class Example:
    #
    @property  # first decorate the getter method
    def value(self) -> int:  # This getter method name is *the* name
        return self._value

    #
    @value.setter  # the property decorates with `.setter` now
    def attribute(self, value: int) -> None:  # name, e.g. "attribute", is the same
        self._value = value  # the "value" name isn't special

    #
    @value.deleter  # decorate with `.deleter`
    def value(self) -> None:  # again, the method name is the same
        del self._value

    def __init__(self, value: int = 0) -> None:
        self._value = value

    def function_1(self, a: int, b: int) -> int:
        return int(a) + int(b)

    def function_2(self, a: float, b: float) -> float:
        try:
            c = a / b
            return c
        except Exception as exc:
            raise DataError("Division by zero!") from exc
