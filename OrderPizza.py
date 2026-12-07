# OrderPizza.py
# This program takes user input for pizza toppings and quantities and outputs a recipe
import Pizza as p;

pizzaclass = p.Pizza()

def ChooseCrust():
	while True:	
		print("Crust Options: Regular(1a) or Gluten Free(1b)")
		crust = input("Choose crust type: ").lower()
		if crust == "1a" or crust == "1b":
			print(pizzaclass.add_crust(crust))
			break
		else:
			print("Error: Invalid crust type")
			continue
		

def ChooseOptions():
	print("Toppings")
	total = 0
	while total < 7:
		try:
			print("Item # | Category | Measure | Max Quantity |\n| 2 | Red Sauce | 1/4 cup | 2 |\n| 3 | Pizza cheese | 1/4 cup | 2 |\n| 4 | Diced onion | 1/8 cup | 2 |\n| 5 | Diced green pepper | 1/8 cup | 2 |\n| 6 | Pepperoni | 2 pieces | 4 |\n| 7 | Sliced mushroom | 1/8 cup | 2 |\n| 8 | Diced jalapenos | 1/8 cup | 2 |\n| 9 | Sardines | each | 4 |\n| 10 | Pineapple Chunks | 2 pieces | 4 |\n| 11 | Tofu | 1/4 cup | 2 |\n| 12 | Ham Chunks | 4 pieces | 4 |\n| 13 | Dry red pepper | Generous sprinkle | 4 |\n| 14 | Dried basil | Generous sprinkle | 2 |\n| 15 | Finished! |")
			input1 = input("Choose Ingredient to add: ")
			if input1 == "15":
				break
			input2 = int(input("How many would you like: "))
			if total + input2 > 7:
				print(f"Sorry, thats too many toppings! You currently have {total} of 7 ingredients chosen.")
				continue
			print(pizzaclass.add_option(input1, input2))
			total += input2
		except ValueError as e:
			print(f"Error: {e}")
