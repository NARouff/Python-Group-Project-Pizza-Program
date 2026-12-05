# Pizza.py
# This is the object definitions for pizza and pizza ingredients

class Pizza:
    pass; #temp filler 
class Ingredients:
    def __init__(self, name="", item_number=0, measure="", max_qty=1):
        self.name = name
        self.item_number = item_number
        self.measure = measure
        self.max_qty=1
    def __str__(self):
        return f"{self.item_number}: {self.name}, Measure: {self.measure}, Max Qty: {self.max_qty}x"
    def __repr__(self):
        return f"{self.item_number}: {self.name}, Measure: {self.measure}, Max Qty: {self.max_qty}x"
    


# creates all possible ingredients as an instance of the Ingredients class
i1a =  Ingredients("Crust - regular", "1a", "each", 1)      
i1b =  Ingredients("Crust - gluten-free", "1b", "each", 1)
i2 =  Ingredients("Red Sauce", "2", "1/4 cup", 2)
i3 =  Ingredients("Pizza cheese", "3", "1/4 cup", 2)
i4 =  Ingredients("Diced onion", "4", "1/8 cup", 2)
i5 =  Ingredients("Diced green pepper", "5", "1/8 cup", 2)
i6 =  Ingredients("Pepperoni", "6", "2 pieces", 4)
i7 =  Ingredients("Sliced mushroom", "7", "1/8 cup", 2)
i8 =  Ingredients("Diced jalapenos", "8", "1/8 cup", 2)
i9 =  Ingredients("Sardines", "9", "each", 4)
i10 =  Ingredients("Pineapple Chunks", "10", "2 pieces", 4)
i11 =  Ingredients("Tofu", "11", "1/4 cup", 2)
i12 =  Ingredients("Ham Chunks", "12", "4 pieces", 4)
i13 =  Ingredients("Dry red pepper", "13", "Generous sprinkle", 4)
i14 =  Ingredients("Dried basil", "14", "Generous sprinkle", 2)



# create empty list for crusts in toppings
crusts = [] 
toppings = []

# appends crusts to list
crusts.append(i1a)
crusts.append(i1b)

# appends toppings to list
toppings.append(i2)
toppings.append(i3)
toppings.append(i4)
toppings.append(i5)
toppings.append(i6)
toppings.append(i7)
toppings.append(i8)
toppings.append(i9)
toppings.append(i10)
toppings.append(i11)
toppings.append(i12)
toppings.append(i13)
toppings.append(i14)

# I split them into two separate lists to make it easier in the selection step.


# create two functions to print the list contents for use in selection menu.
def display_crust():
    for item in crusts:
        print(item)


def display_toppings():
    for item in toppings:
        print(item)
