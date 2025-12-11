number = int(input())
print("Starts from",number)
while number <= 20:
    print(number)
    number += 1
    if number == 13:
     
    
count = 0  # Initialize a counter for the numbers entered
number = None # Initialize number variable before the loop

print("Enter numbers repeatedly. Enter 0 to stop the program.")

while number != 0:
    try:
        # Ask the user for input inside the loop
        user_input = input("Enter a number: ")
        number = int(user_input)
        
        # If the number is not 0, count it. 
        # The condition `number != 0` ensures we don't count the '0' used to exit the loop.
        if number != 0:
            count += 1
            
    except ValueError:
        # Handle cases where the user types something that isn't a valid integer
        print("Invalid input. Please enter a whole number or 0 to exit.")

# The loop terminates when number becomes 0
print(f"You entered a total of {count} numbers (excluding the final 0).")

for item in range(0, 5):
    if item == 2:
        break
    print(item)
    
name = "development"
for char in name:
    print(char)
    

for number in range(2, 51, 2):
    print(number)


for row in range(5):
 for col in range(5):
        print("*", end="")
        print()
        

for row in range(5):
    for column in range(row + 1):
        print("*", end="")
    print()
    


    



       
   

   
