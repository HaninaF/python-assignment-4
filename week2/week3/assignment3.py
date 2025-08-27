def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        print(f"no discount applied. The final price is: {original_price}")
original_price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))
result = calculate_discount(original_price, discount_percentage)
print(f"The final price is: {result}")

