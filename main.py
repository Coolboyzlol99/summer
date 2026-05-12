#Starting print
print("In this program I have made a code which tells you the weather.")

#Taking the weather input
weather = int(input("Enter the temperature in Celsius: "))

#Telling the weather
if weather > 40:
    print("It is very hot.")
elif weather > 30 < 40:
    print("It is hot.")
elif weather > 20 < 30:
    print("It is pleasant.")
elif weather > 10 < 20:
    print("It is cold.")
else:
    print("It is very cold.")

#Ending print
print("Thank you! Hopefully this program helped you.")
