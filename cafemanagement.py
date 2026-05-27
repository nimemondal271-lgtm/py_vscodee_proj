#Define the menu of resturant
menu = {
    'Pizza':99,
    'Pasta':60,
    'Burgar':40,
    'Frenchfry':50,
    'Coffe':30,
    'Cold Coffe':45,
    'Mojito':65
}

#Greet
print("Welcome to Moon Night Cafe")
print("Pizza: Rs99\nPasta: Rs60\nBurgar: Rs40\nFrenchfry: Rs50\nCoffe: Rs30\nCold Coffe: Rs45\nMojito: Rs65")

order_total = 0
#99 + 50 = 149


item_1 = input("Enter your first item that you want to order = ")
if item_1 in menu:
    order_total += menu[item_1] #0 + 99 
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not available yet!")

    another_order = input("Do you want to order another item? (yes/no) = ")
    if another_order =="Yes":
        item_2 =input("Enter the name of second item")
        if item_2 in menu:
            order_total += menu[item_2]
            print(f"item {item_2} has been added to your order")
        else:
            print(f"Ordered item{item_2} is not avaialable yet!")
            print(f"The total amount of items to pay {order_total}")
            



 
