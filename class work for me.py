# Program to display odd numbers from user's input to 50

num = int(input("Enter any number: "))

count = 0

while num <= 50:
    count += 1

    if num % 2 != 0:
        print(num)

    num += 1

print("Total number of iterations:", count)

