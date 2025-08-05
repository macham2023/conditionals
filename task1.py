#TASK
'''
MOVIE TICKET DISCOUNT
you are building a movie ticketing system.
Instruction: ask user for their age:
1.person 18 older can buy a ticket. output "can buy ticket"
2.if they are 60 or older,they get "senior discount". output "senior discount"
3.if they're under 18 and 12 years or older,the can buy teen ticket. output "teen ticket"
otherwise,they can buy "kids ticket"
'''
person_age = int(input("Enter your age:"))
if person_age >= 18:
    print("can buy ticket")
    if person_age >= 60:
        print("senior discount")
  
else:
    if person_age >= 12:
        print("teen ticket")
    else:
        print("Kids ticket")

#TASK2
SMARTPHONE PURCHASE
1.check if the budget is atleast $500,if it is,check if the budget is $1000 or more,then recommend "Google Pixel 9pro", otherwise,recommend "Iphone".
2.if budget is below $500,if it is,and atleast $200,then recommend "Redmi" otherwise,recommend "save more" 
ask user to input budget
budget = float(input("Enter your budget\n::"))

if budget >= 500:
    if budget >= 1000:
        print("Google Pixel 9pro")
    else:
        print("Iphone")
else:
    if budget >= 200:
        print("Redmi")
    else:
        print("save more")
'''
'''
#TASK3
only students that registered are eligible for exams.any student that has not registered should be denied access with message "Access Denied".
1.In as much as students have registered, if they haven't pais fees,the should be denied access to exams with message "pay your fees".
2.If they have paid and have internet access,message "Allow access", else, check your internetconnection"


student = {
    "name" : "legolas",
    "has_registered" : True,
    "has_paid" : True,
    "has_internet" : False
}

registered = student["has_registered"]
paid_fee = student["has_paid"]
internet = student["has_internet"]
if registered:
    if paid_fee:
        if internet :
            print("allow access")
        else:
            print("check internet connection")
    else:
        print("Pay your fees")
else:
    print("Access denied")

'''
#TASK4

account_balance = 10_000

withdraw = float(input("Enter amount::\n"))
if withdraw > 0 and  withdraw <= account_balance:
    if withdraw % 1000 == 0:
        account_balance -= withdraw
        print("you have been paid")
    else:
        print("Invalid amount")
elif  withdraw > account_balance:
    print("Insufficient funds")
else:
    print("Out of range")
print(f"Your balance is :, {account_balance}")








