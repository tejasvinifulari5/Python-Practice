#Write a python program which will keep adding a stream of numbers inputted by the user. The adding stops as soon as user presses q key on the keyboard.

import datetime

total = 0
items = []

print("------ Welcome to Simple Billing System ------")

while(True):
    UserInput = input("Enter the item name or press q to quit: \n ")

    if(UserInput != 'q'):
        price = int(input("Enter the item price: \n "))
        quantity = int(input("Enter quantity: \n "))

        item_total = price * quantity
        total = total + item_total

        items.append((UserInput, price, quantity, item_total))

        print(f"{UserInput} added successfully!")
        print(f"Order total so far: {total}\n")

    else:
        print("\n----------- BILL SUMMARY -----------")
        print("Date:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("------------------------------------")
        print(f"{'Item':<15}{'Price':<10}{'Qty':<5}{'Total':<10}")
        print("------------------------------------")

        for name, price, quantity, item_total in items:
            print(f"{name:<15}{price:<10}{quantity:<5}{item_total:<10}")

        print("------------------------------------")
        print(f"Subtotal: {total}")

        # Apply Discount
        discount = 0
        if total > 1000:
            discount = total * 0.10
            total = total - discount
            print(f"Discount (10%): -{discount}")

        # Apply GST
        gst = total * 0.18
        grand_total = total + gst

        print(f"GST (18%): +{gst}")
        print("------------------------------------")
        print(f"Grand Total: {grand_total}")
        print("------------------------------------")
        print("Thanks for shopping with us!")

        # Save bill to file
        with open("bill.txt", "w") as file:
            file.write("------ BILL SUMMARY ------\n")
            file.write("Date: " + datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S") + "\n\n")
            for name, price, quantity, item_total in items:
                file.write(f"{name} | Price: {price} | Qty: {quantity} | Total: {item_total}\n")
            file.write(f"\nSubtotal: {total}\n")
            file.write(f"Discount: {discount}\n")
            file.write(f"GST: {gst}\n")
            file.write(f"Grand Total: {grand_total}\n")

        break
