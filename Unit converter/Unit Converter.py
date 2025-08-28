def km_to_miles(km):
    return km * 0.621371

def c_to_f(c):
    return (c * 9/5) + 32

def kg_to_pounds(kg):
    return kg * 2.20462

print("Unit Converter")
print("Options:")
print("1. Kilometers to Miles")
print("2. Celsius to Fahrenheit")
print("3. Kilograms to Pounds")

choice = input("Choose conversion (1/2/3): ")

if choice == '1':
    km = float(input("Enter kilometers: "))
    print(f"{km} km = {km_to_miles(km):.2f} miles")
elif choice == '2':
    c = float(input("Enter Celsius: "))
    print(f"{c}°C = {c_to_f(c):.2f}°F")
elif choice == '3':
    kg = float(input("Enter kilograms: "))
    print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")
else:
    print("Invalid option.")
