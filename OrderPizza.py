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
	while True:
		try:
			#print("Item # | Category | Measure | Max Quantity |\n| 2 | Red Sauce | 1/4 cup | 2 |\n| 3 | Pizza cheese | 1/4 cup | 2 |\n| 4 | Diced onion | 1/8 cup | 2 |\n| 5 | Diced green pepper | 1/8 cup | 2 |\n| 6 | Pepperoni | 2 pieces | 4 |\n| 7 | Sliced mushroom | 1/8 cup | 2 |\n| 8 | Diced jalapenos | 1/8 cup | 2 |\n| 9 | Sardines | each | 4 |\n| 10 | Pineapple Chunks | 2 pieces | 4 |\n| 11 | Tofu | 1/4 cup | 2 |\n| 12 | Ham Chunks | 4 pieces | 4 |\n| 13 | Dry red pepper | Generous sprinkle | 4 |\n| 14 | Dried basil | Generous sprinkle | 2 |\n| 15 | Finished! |")
			if len(pizzaclass.get_options()) == 7:
				print("You have reached the maximum number of toppings. Order Complete.")
				break

			toppings_menu = pizzaclass.get_menu_toppings()
			chosen = pizzaclass.get_options()
			for item_id, (name, measure, max_qty) in toppings_menu.items():
				if item_id not in chosen:
					print(f"{item_id} : {name}")
			ingredient_input = input("Choose Ingredient to add: ")
			if ingredient_input in toppings_menu and ingredient_input not in chosen:
				print(f"You can have up to {toppings_menu[ingredient_input][2]} of {toppings_menu[ingredient_input][1]}")
				qty_input = int(input("How many would you like?: "))
				if qty_input <= toppings_menu[ingredient_input][2]:
					print(pizzaclass.add_option(ingredient_input, qty_input))
				else:
					print("Error: Invalid quantity")
					continue
			else:
				print("Error: Invalid topping")
				continue

			#print("Item # | Category | Measure | Max Quantity |\n| 2 | Red Sauce | 1/4 cup | 2 |\n| 3 | Pizza cheese | 1/4 cup | 2 |\n| 4 | Diced onion | 1/8 cup | 2 |\n| 5 | Diced green pepper | 1/8 cup | 2 |\n| 6 | Pepperoni | 2 pieces | 4 |\n| 7 | Sliced mushroom | 1/8 cup | 2 |\n| 8 | Diced jalapenos | 1/8 cup | 2 |\n| 9 | Sardines | each | 4 |\n| 10 | Pineapple Chunks | 2 pieces | 4 |\n| 11 | Tofu | 1/4 cup | 2 |\n| 12 | Ham Chunks | 4 pieces | 4 |\n| 13 | Dry red pepper | Generous sprinkle | 4 |\n| 14 | Dried basil | Generous sprinkle | 2 |\n| 15 | Finished! |")
			if len(pizzaclass.get_options()) == 7:
				print("You have reached the maximum number of toppings. Order Complete.")
				break

			exit_input = input("Do you want to quit? [y/N]")
			if exit_input == "y" or exit_input == "Y":
				print("Order Complete.")
				break

		except ValueError as e:
			print(f"Error: {e}")

def DisplayPizza():
	try:
		crust = pizzaclass.get_crust()
		toppings = pizzaclass.get_options()
		menu = pizzaclass.get_menu()

		print("Your pizza recipe: ")
		print(f"{menu[crust][0]}")
		for item, qty in toppings.items():
			print(f"{menu[item][0]}: {qty} x {menu[item][1]}")
	except ValueError as e:
		print(f"Error: {e}")