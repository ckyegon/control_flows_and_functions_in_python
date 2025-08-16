#!/bin/python3



def calculate_discount(price, discount):
    discount = discount * 0.01
    if discount >= 0.2:
        result = (1 - (discount)) * price
        return result, f": new price after discount"
    else:
        return price, f": price of original item"

 
price = int(input("Enter originl price of item: "))
discount = int(input("Enter discount of item in (%): "))

 
print(calculate_discount(price, discount))





