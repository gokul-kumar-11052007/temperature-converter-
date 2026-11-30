# Temperature Converter

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose an option (1 or 2): ")

try:
    temperature = float(input("Enter temperature: "))

    if choice == "1":
        result = (temperature * 9 / 5) + 32
        print(f"{temperature} C = {result:.2f} F")
    elif choice == "2":
        result = (temperature - 32) * 5 / 9
        print(f"{temperature} F = {result:.2f} C")
    else:
        print("Invalid choice.")
except ValueError:
    print("Please enter a valid number.")
