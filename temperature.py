from exceptions import Invalid_Temperature_Error

#Class
class Temperature:
    ABSOLUTE_ZERO_C = -273.15
    ABSOLUTE_ZERO_F = -459.67
    
    #Magic method
    def __init__(self, value = 20.0, scale = "C"):
        self.value = value
        self.scale = scale.upper()

    def __str__(self):
        return f"{self.value:.2f} {self.scale}"

    #Getter method
    def get_value(self):
        return self.value
  
    #Setter method
    def set_value(self, temp):
        limit = self.ABSOLUTE_ZERO_F if self.scale == "F" else self.ABSOLUTE_ZERO_C
        if temp < limit:
            raise Invalid_Temperature_Error(f"Temperature cannot be below absolute zero({limit} {self.scale})")
        self.value = t
        

    # Instance method
    def convertToFahrenheit(self):
        if self.scale == "F":
            return self
        return Temperature((self.value * 9/5) + 32, "F")

    def convertToCelsius(self):
        if self.scale == "C":
            return self
        return Temperature((self.value - 32) * 5/9, "C")

    
        




