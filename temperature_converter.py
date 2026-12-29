"""celsius = float(input("Temperature in °C: "))

if celsius < -273.15:
    print("Invalid: below absolute zero")
else:
    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")
   """ 
# Different way to write the same program
def to_fahrenheit(c):
    return c * 9 / 5 + 32


def to_kelvin(c):
    return c + 273.15
celsius = float(input("Temperature in celsius °C: "))
if celsius < -273.15:
    print("Invalid; below absolute zero")
else:
    print(f"Fahrenheit {to_fahrenheit(celsius):.2f} °F")
    print(f"Kelvin {to_kelvin(celsius):.2f} K")