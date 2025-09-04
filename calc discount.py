def calculate_discount(price, discount_Percent):
   if discount_percent>=20:
       return price-(price*discount_percent/100)
   else:
       return price
    
#ask for input
price=float(input("enter original price:"))
discount_percent=float(input("enter discount percentage:"))

final_price=calculate_discount(price, discount_percent)

#print results
print("final price:",final_price)
