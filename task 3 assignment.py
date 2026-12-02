#voters card

Allow_count = 0

while True:
    name = input("Enter voter's name (or type exit to stop): ")

    if name.lower() == "exit" or name.lower() == "quit":
        break

    age = int(input("Enter voter's age: ")) #person's age

    pvc = input("Do you have a PVC? (yes/no): ")

    if age >= 18 and pvc.lower() == "yes":
        print(name, "is ALLOW to vote.")
        Allow_count += 1

    else:
        print(name, "is NOT ALLOWED to vote.")

    print("--------------------------")

print("System Shutting Down")
print("Total Allow voters:", Allow_count)
