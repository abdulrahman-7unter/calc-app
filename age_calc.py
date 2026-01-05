print("#" * 80)
print("  You can Write The First Letter Or Full Name Of The Time Unit  ".center(80,"#"))
print("#" * 80)

age = int(input("Please Write Your Age ").strip())


unit = input("Please Choose Time Unit: Months, ?Weeks, ?Days ").strip().lower()



months = int(age)* 12
weeks = int(age)* 4
days = int(age)* 365


if unit == 'months' or unit == "m":
    
    print("You choosed The Unit Months")
    print(f'You Lived for {months:,}Months. ')


elif unit == 'weeks' or unit == "w":
    
    print("You choosed The Unit weeks")
    print(f'You Lived for {weeks:,}weeks. ')


elif unit == 'days' or unit== 'd':
    
    print("You choosed The Unit days")
    print(f'You Lived for {days:,}days. ')



