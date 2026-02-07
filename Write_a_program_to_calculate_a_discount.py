discount_1 = 20 
discount_2 = 10 
per_dis_1= 0.20
per_dis_2= 0.10
total = int(input("enter a total: "))
if(total >= 500):
    a = total * per_dis_1
    a_1= total - a
    print("your total price is: ", a_1, "your discount is: ",a)
elif(total >= 200):
     b = total * per_dis_2
     b_1= total - b
     print("your total price is: ", b_1 , "your discount is: ",b)
else:
    print("no discount")