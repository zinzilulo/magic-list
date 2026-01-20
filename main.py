from typing import Any

from magic import (
    WrapperList,
    select,
    select_all,
)


class Widget:
    def __init__(self, name: str, category: str, enabled: bool = True) -> None:
        self.name = name
        self.category = category
        self.enabled = enabled

    def enable(self) -> None:
        self.enabled = True
        print(f"[ENABLE]  {self.name}")

    def disable(self) -> None:
        self.enabled = False
        print(f"[DISABLE] {self.name}")

    def delete(self) -> None:
        print(f"[DELETE]  {self.name}")
        self.__container__.remove(self)

    def rename(self, new_name: str) -> None:
        print(f"[RENAME]  {self.name} -> {new_name}")
        self.name = new_name

    def __repr__(self) -> str:
        return f"Widget(name={self.name!r}, category={self.category!r}, enabled={self.enabled})"


widgets = WrapperList(
    None,
    [
        Widget("alpha", "system"),
        Widget("beta", "system"),
        Widget("gamma", "user"),
    ],
)

print("\nInitial widgets:")
print(widgets)

print("\nDisable all system widgets:")
select_all(widgets, category="system").disable()

print("\nState after disabling system widgets:")
print(widgets)

print("\nRename widgets whose name starts with 'g' or 'd':")
select_all(widgets, re_name="^[gd]").rename(new_name="renamed")

print("\nState after rename:")
print(widgets)

print("\nEnable all widgets NOT in category 'system':")
select_all(widgets, category="system", reverse=True).enable()

print("\nState after reverse selection:")
print(widgets)

print("\nDelete first disabled widget:")
select(widgets, enabled=False).delete()

print("\nState after delete:")
print(widgets)

print("\nCalling methods on an empty selection (no crash):")
select(widgets, name="does-not-exist").disable()
select_all(widgets, name="does-not-exist").delete()

print("\nFinal widgets:")
print(widgets)
