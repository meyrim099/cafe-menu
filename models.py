class Dish:
    def __init__(self, name, price, calories):
        self._name = name
        self._price = price
        self._calories = calories

    def __str__(self):
        return f"{self._name} — {self._price} тг, {self._calories} ккал"

    def is_light(self):
        return self._calories < 400