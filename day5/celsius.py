class celsius:
    def __init__(self, temp):
        self.temp = temp

    def to_fahrenheit(self):
        return (self.temp * 9/5) + 32
temp=int(input("enter temperature in celsius:"))
c1=celsius(temp)
print("temperature in fahrenheit:",c1.to_fahrenheit())