import re
from typing import Callable, Iterable


class FunctionApplier:
    def __init__(self, __function_name: str, __iterable: Iterable) -> None:
        self.__function_name__ = __function_name
        self.__container__ = __iterable

    def __call__(self, **kwargs) -> None:
        for i in range(len(self.__container__) - 1, -1, -1):
            self.__container__[i].__getattribute__(self.__function_name__)(**kwargs)


class MultiSelector(list):
    def __init__(self, __iterable: Iterable) -> None:
        super().__init__(__iterable)

    def __getattr__(self, __name: str) -> FunctionApplier:
        return FunctionApplier(__name, self)


class EmptySelector:
    def __init__(self) -> None:
        def empty_function(*args, **kwargs):
            pass

        self.empty_function = empty_function

    def __len__(self) -> int:
        return 0

    def __getattr__(self, __object) -> Callable:
        return self.empty_function


class WrapperList(list):
    def __init__(
        self, __container: Iterable | None = None, __iterable: Iterable | None = None
    ) -> None:
        list.__init__([])
        if not __container == None:
            self.__container__ = __container
        else:
            self.__container__ = self
        if not __iterable == None:
            self.extend(__iterable)

    def append(self, __object) -> None:
        __object.__setattr__("__container__", self.__container__)
        return super().append(__object)

    def insert(self, __index: int, __object) -> None:
        __object.__setattr__("__container__", self.__container__)
        return super().insert(__index, __object)

    def extend(self, __iterable: Iterable) -> None:
        for i in __iterable:
            i.__setattr__("__container__", self.__container__)
        return super().extend(__iterable)

    def __setitem__(self, __index: int, __value) -> None:
        if isinstance(__index, slice):
            for i in __value:
                i.__setattr__("__container__", self.__container__)
        else:
            __value.__setattr__("__container__", self.__container__)
        super().__setitem__(__index, __value)


def select_all(__iterable: Iterable, reverse: bool = False, **kwargs) -> MultiSelector:
    result = []
    for i in __iterable:
        tmp = True
        for j in kwargs.keys():
            if j.startswith("re_"):
                if not re.search(kwargs[j], getattr(i, j[3:])):
                    tmp = False
                    break
            else:
                if not kwargs[j] == getattr(i, j):
                    tmp = False
                    break
        if tmp and not reverse:
            result.append(i)
        elif not tmp and reverse:
            result.append(i)
    return MultiSelector(result)


def select(
    __iterable: Iterable, reverse: bool = False, **kwargs
) -> EmptySelector | object:
    for i in __iterable:
        tmp = True
        for j in kwargs.keys():
            if j.startswith("re_"):
                if not re.search(kwargs[j], getattr(i, j[3:])):
                    tmp = False
                    break
            else:
                if not kwargs[j] == getattr(i, j):
                    tmp = False
                    break
        if tmp and not reverse:
            return i
        elif not tmp and reverse:
            return i
    return EmptySelector()
