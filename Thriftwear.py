store_name = "thrift wear"

print("WELCOME TO", store_name)
print("THRIFT WEAR SALES SYSTEM" . center (40))


customer_name = input("enter customer's full name:")
customer_balance = float(input("enter customer's account balance:"))
product_purchased = input("enter product purchased: ")
unit_price = int(input("enter product unit price: "))
quantity = int(input("enter quantity purchased: "))
customer_membership_status = input("Do you have a membership card? (yes/no):").strip().lower() == "yes"


# TASK 2: ARITHMETIC OPERATIONS
sub_total = unit_price * quantity


if quantity >= 5:
    discount = sub_total * 0.10                
else:
    discount = 0

    final_amount = sub_total - discount
    

    quantity_remainder = quantity % 2
double_quantity_price =unit_price ** 2
items_per_group = quantity // 2



#TASK 3: APPLY CONDITIONAL STATEMENTS
if quantity_remainder == 0:
    quantity_type = "Even"
else:
    quantity_type = "Odd"

if final_amount >= 100000:
    purchase_category = "Premium Purchase"

else:
    purchase_category = "Regular Purchase"


# TASK 4: APPLY LOGICAL OPERATIONS
membership_status = input("Do you have a membership card? (yes/no):").strip().lower() == "yes"
has_membership_card = membership_status == "yes"
no_membership_card = membership_status == "no"


if (final_amount >= 50000 and quantity  >= 3) or has_membership_card:
    free_delivery = "eligible for free delivery"
else:
    free_delivery = "not eligible for free delivery"



#TASK 5 GENERATE SALES RECEIPT
print()
print(f"store_name: THRIFT WEAR")
print(f"customer name: {customer_name}")
print(f"product Purchased: {product_purchased}")
print(f"unit price: ₦{unit_price: .2f}")
print(f"quantity purchased: {quantity}")


print("-" * 24)

print(f"subtotal: ₦{sub_total: .2f}")
print(f"discount: ₦{discount: .2f}")
print(f"final amount payable: ₦{final_amount: .2f}")



print("-" * 24)

print(f"quantity classification: {quantity_type}")
print(f"double quantity price: ₦{double_quantity_price: .2f}")
print(f"items per group of 2: {items_per_group}")
print(f"purchase category: {purchase_category}")
print(f"membership status {has_membership_card}")
print(f"free delivery: {free_delivery}")


print("-" * 24)
print("THANK YOU FOR SHOPPING WITH US!")