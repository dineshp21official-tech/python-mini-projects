print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Celsius to Kelvin")
print("3. Fahrenheit to Celsius")
print("4. Fahrenheit to Kelvin")
print("5. Kelvin to Celsius")
print("6. Kelvin to Fahrenheit")

choice = int(input('Enter the choice(1-6):'))


match choice:
    case 1:
        c =float(input("Enter temperature in Celsius: "))
        f = (c * 9/5) + 32
        print("Temperature in Fahrenheit =", f)

    case 2:
        c = float(input("Enter temperature in Celsius: "))
        k = c + 273.15
        print("Temperature in Kelvin =", k)

    case 3:
        f = float(input("Enter temperature in Fahrenheit: "))
        c = (f - 32) * 5/9
        print("Temperature in Celsius =", c)

    case 4:
        f = float(input("Enter temperature in Fahrenheit: "))
        k = (f - 32) * 5/9 + 273.15
        print("Temperature in Kelvin =", k)

    case 5:
        k = float(input("Enter temperature in Kelvin: "))
        c = k - 273.15
        print("Temperature in Celsius =", c)

    case 6:
        k = float(input("Enter temperature in Kelvin: "))
        f = (k - 273.15) * 9/5 + 32
        print("Temperature in Fahrenheit =", f)
