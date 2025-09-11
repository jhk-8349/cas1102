class Temperature:
    unit = "Celsius"

    def __init__(self, value):
        self.value = value

    def display(self):
        print(self.unit, self.value)

    @classmethod
    def change_unit(cls, new_unit):
        cls.unit = new_unit

    @staticmethod
    def to_fahrenheit(celsius):
        return 1.8 * celsius + 32

# STEP 2 - A    
temp = Temperature(100)
temp.display()

# STEP 2 - B
print(Temperature.to_fahrenheit(100))

# STEP 2 - C
temp.change_unit("Kelvin")
temp.display()

# STEP 2 - D
'''
Since attribute 'unit' is class attribute belongs to the class 'Temperature', all of instance shares attribute 'unit'.
temp.change_unit changes value of class attribute 'init', the result shared to all of temperature class instance.
'''