# if - elif - else statements

marks = 60

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")



# match - case statements

day = "sunday"

match day:
    case "monday":
        print("It's the start of the week!")
    case "tuesday":
        print("It's Tuesday!")
    case "wednesday":
        print("It's Wednesday!")
    case "thursday":
        print("It's Thursday!")
    case "friday":
        print("It's Friday!")   
    case "saturday":
        print("It's the weekend!")
    case "sunday":
        print("It's the weekend!")
    case _:
        print("Invalid day of the week!")

    
    # for loop - 

for i in range(5):
    print("Iteration:", i)


# while loop
count = 0
while count < 5:
    print("Count:", count)
    count += 1


# nested loops
for i in range(3):
    for j in range(2):
        print(f"Outer loop iteration: {i}, Inner loop iteration: {j}")
        


# break statement
for i in range(10):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    print("Iteration:", i)


# continue statement
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print("Odd number:", i)


# pass statement
for i in range(5):  
    if i == 2:
        pass  # Placeholder for future code
    print("Iteration:", i)
