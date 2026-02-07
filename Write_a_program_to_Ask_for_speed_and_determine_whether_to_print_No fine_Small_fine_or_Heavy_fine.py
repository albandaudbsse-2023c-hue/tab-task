a = int(input("Enter the speed of the vehicle (in km/h): "))
if a <= 60:
    print("No fine")        
elif a <= 80:
    print("Small fine")
else:
    print("Heavy fine")