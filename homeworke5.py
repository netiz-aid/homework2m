class Distance:
    def __init__(self, value, unit):
        self.value = value
        self.unit = unit


    def __str__(self):
        return f"{self.value} {self.unit}"


    def to_meters(self):
        if self.unit == "cm":
            return self.value / 100
        elif self.unit == "m":
            return self.value
        elif self.unit == "km":
            return self.value * 1000
        else:
            raise ValueError("Неизвестная единица измерения")


    @staticmethod
    def from_meters(value, unit):
        if unit == "cm":
            return value * 100
        elif unit == "m":
            return value
        elif unit == "km":
            return value / 1000
        else:
            raise ValueError("Неизвестная единица измерения")


    def __add__(self, other):
        if not isinstance(other, Distance):
            return NotImplemented


        total_meters = self.to_meters() + other.to_meters()

        new_value = Distance.from_meters(total_meters, self.unit)

        return Distance(new_value, self.unit)

d = Distance(25, 'km')
d1 = Distance(50, 'cm')

print((d))
print((d1))
print((d1 + d))