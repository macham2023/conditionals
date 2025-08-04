
name = "Tanko"
if name == "Tanko":
    name = "Godiya"
    print(name)
print(name)


name = "Tanko"
def trial():
    name = "TK"
    if name == "TK":
        name = "Godiya"
        print(name)
trial()
print(name)

#if else
num = 10
if num > 10:
    print("inside if-block")
elif num == 10:
    print("correct")


#TASK

score = float(input("enter score:"))

if score >= 70 and score <= 100:
    print("score is A")
elif score >= 50 and score <= 69.9:
    print("score is B")
elif score >= 40 and score <= 49.9:
    print("score is C")
elif score >= 30 and score <= 39.9:
    print("score is D")
elif score >= 0 and score <= 30:
   print("score is F")
else:
    print("invalid score")

a = 20
b = 44
if a >= b:
    pass

#TASK
customer = {
    "name" : "Godiya",
    "order_amount" : 25000,
    "loyalty_card" : True,
    "is_student" : False

}

discount_percentage = 0
order_amount = customer["order_amount"]
if customer["loyalty_card"]:
    discount_percentage += 10
if order_amount > 20_000:
    if order_amount:
        discount_percentage += 5
    else:
        print("Free Drink")
if customer["is_student"]:
    discount_percentage += 5
discount = (discount_percentage / 100) * order_amount
customer.update({
    "discount" : discount,
    "discount_percentage" : discount_percentage,
    "amount_to_pay" : order_amount - discount
})

customer_summary = {"customer1" : customer}
print(customer_summary)



































