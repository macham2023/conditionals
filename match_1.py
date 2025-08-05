#MATCH
'''
color = "red"
match color:
    case "blue":
        print("blue")
    case "white":
        print("white")
    case "red":
        print("red")
    case "violet":
        print("violet")
   
    case _:
        print(f"No match case for, {color}")

day = 4
match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Today is a weekday")
    case 6 | 7:
        print("I love weekend")
'''
month = 5
day = 4
match day:
    case 1| 2| 3 | 4 | 5 if month == 4:
        print("A weekday in April")
    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("A weekday in May")
    case _:
        print("No match")








