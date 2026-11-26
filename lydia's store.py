store_name = "Lydia's Superstore"
customer_name = "flourish harry" 
product_name = "pack of snickers chocolate"
unit_price =  2500
item_purchased = 12
quantity_available = 225
delivery_fee = 3500
payment_confirmation = "Payment has been confirmed. Thank you for your purchase!"

sub_total = unit_price * item_purchased + delivery_fee
grand_total = sub_total + delivery_fee
remaining_stock = quantity_available - item_purchased
average_cost_per_item = grand_total / item_purchased


print(store_name.upper())
print("ORDER RECEIPT".center(40))
print(customer_name.upper())
print(sub_total)
print(average_cost_per_item)
print(payment_confirmation)