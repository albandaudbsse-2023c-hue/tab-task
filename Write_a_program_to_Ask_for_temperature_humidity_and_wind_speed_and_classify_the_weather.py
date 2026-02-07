temp = float(input("Enter temperature: "))
humidity = float(input("Enter humidity: "))
wind = float(input("Enter wind speed: "))
if (20 <= temp <= 30) and (30 <= humidity <= 60) and (5 <= wind <= 15):
    print("Pleasant")
elif (15 <= temp <= 35) and (20 <= humidity <= 80) and (0 <= wind <= 30):
   print("Normal")
else:
    print("Harsh")