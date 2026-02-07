a = int(input("enter the price of the item: "))
if a >= 1000:
    discount = a * 0.10
    final_price = a - discount
    print("The final price after 10% discount is:", final_price)   
elif a >= 500:
    discount = a * 0.05
    final_price = a - discount
    print("The final price after 5% discount is:", final_price)     
else:
    print("No discount applicable. The final price is:", a)  