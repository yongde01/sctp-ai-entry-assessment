# Question 2 - Arrays and Loops
# Topic: Inventory Tracker
#
# Task 1:
# Declare an empty list called inventory to store item names as strings.

# Add your code here
inventory_list=[]

# Task 2:
# Write a function called addItem(itemName) that adds the given item to the
# inventory list. If the item already exists, print a message instead of adding it.
# Example message: "Mouse is already in inventory."

def addItem(itemName):
    # Add your code here
    # check if itemname is not in the inventory list
    if itemName not in inventory_list:
        #append itemName
        inventory_list.append(itemName)
    else:
        #print error if itemName is already in the inventory
        print(f"Error: {itemName} is already in inventory.") 

# Task 3:
# Write a function called listInventory() that prints all items in the inventory.
# If the inventory is empty, print: "Inventory is empty."

def listInventory():
    # Add your code here
        # printing of inventory list
        print(f"Inventory:{inventory_list}")



# Task 4:
# Call the functions in this order and observe the output:
# calling of function to add in the various item
addItem("Laptop")
addItem("Mouse")
addItem("Keyboard")
addItem("Mouse")   # Should trigger duplicate warning
# print the items in the inventory list
listInventory()

# Expected output:
# Mouse is already in inventory.
# Inventory: ['Laptop', 'Mouse', 'Keyboard']
