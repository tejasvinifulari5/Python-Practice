#Write a python program which will keep adding a stream of numbers inputted by the user. The adding stops as soon as user presses q key on the keyboard.

total = 0 
while(True): 
    UserInput = input("Enter the item price or press q to quit: \n ") 
    if(UserInput != 'q'): 
        total = total + int(UserInput) 
        print(f"Order total so far: {total}") 
    else: 
        print(f"Your Bill total is {total}. \nThanks for shopping with us.") 
        break