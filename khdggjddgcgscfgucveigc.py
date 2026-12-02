age =int(input("age:"))
has_id = True

if age >= 18:
    if has_id == True:
        print("You are allowed to enter")
    else:
        print("You need a valid ID ")
else:
    print("You must be at least 18 years")
    