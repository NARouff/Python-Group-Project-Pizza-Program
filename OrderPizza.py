# OrderPizza.py
# This program takes user input for pizza toppings and quantities and outputs a recipe
import Pizza as p;

pizzaclass = p.Pizza()

def ChooseCrust(): #allows user to choose a crust, loops until valid
	while True:	
		print("Crust Options: Regular(1a) or Gluten Free(1b)")
		crust = input("Choose crust type: ").lower()
		if crust == "1a" or crust == "1b":
			print(pizzaclass.add_crust(crust))
			break
		else:
			print("Error: Invalid crust type") #gracious erroring out
			continue
		

def ChooseOptions():
	print("Toppings")
	while True:
		try:
			#this is old ---- print("Item # | Category | Measure | Max Quantity |\n| 2 | Red Sauce | 1/4 cup | 2 |\n| 3 | Pizza cheese | 1/4 cup | 2 |\n| 4 | Diced onion | 1/8 cup | 2 |\n| 5 | Diced green pepper | 1/8 cup | 2 |\n| 6 | Pepperoni | 2 pieces | 4 |\n| 7 | Sliced mushroom | 1/8 cup | 2 |\n| 8 | Diced jalapenos | 1/8 cup | 2 |\n| 9 | Sardines | each | 4 |\n| 10 | Pineapple Chunks | 2 pieces | 4 |\n| 11 | Tofu | 1/4 cup | 2 |\n| 12 | Ham Chunks | 4 pieces | 4 |\n| 13 | Dry red pepper | Generous sprinkle | 4 |\n| 14 | Dried basil | Generous sprinkle | 2 |\n| 15 | Finished! |")
			if len(pizzaclass.get_options()) == 7:
				print("You have reached the maximum number of toppings. Order Complete.") # informs that all possible options have been picked, and it is quiting.
				break

			toppings_menu = pizzaclass.get_menu_toppings() #gets the real topping menu, then the current list of chosen
			chosen = pizzaclass.get_options()
			for item_id, (name, measure, max_qty) in toppings_menu.items(): # loops through the toppings menu to print out the available toppings
				if item_id not in chosen:
					print(f"{item_id} : {name}")
			ingredient_input = input("Choose Ingredient to add: ") #input from user
			if ingredient_input in toppings_menu and ingredient_input not in chosen: # confirm its a real ingredient and it hasn't been chosen already
				print(f"You can have up to {toppings_menu[ingredient_input][2]} of {toppings_menu[ingredient_input][1]}") # tells user max qty
				qty_input = int(input("How many would you like?: ")) # input qty from user
				if qty_input <= toppings_menu[ingredient_input][2]: #checks the qty, then adds
					print(pizzaclass.add_option(ingredient_input, qty_input))
				else:
					print("Error: Invalid quantity") #gracious erroring out
					continue
			else:
				print("Error: Invalid topping") #gracious erroring out
				continue

			#print("Item # | Category | Measure | Max Quantity |\n| 2 | Red Sauce | 1/4 cup | 2 |\n| 3 | Pizza cheese | 1/4 cup | 2 |\n| 4 | Diced onion | 1/8 cup | 2 |\n| 5 | Diced green pepper | 1/8 cup | 2 |\n| 6 | Pepperoni | 2 pieces | 4 |\n| 7 | Sliced mushroom | 1/8 cup | 2 |\n| 8 | Diced jalapenos | 1/8 cup | 2 |\n| 9 | Sardines | each | 4 |\n| 10 | Pineapple Chunks | 2 pieces | 4 |\n| 11 | Tofu | 1/4 cup | 2 |\n| 12 | Ham Chunks | 4 pieces | 4 |\n| 13 | Dry red pepper | Generous sprinkle | 4 |\n| 14 | Dried basil | Generous sprinkle | 2 |\n| 15 | Finished! |")
			if len(pizzaclass.get_options()) == 7:
				print("You have reached the maximum number of toppings. Order Complete.") #stops the loop from asking y/N again, probably don't need the top section in this case, but it's fine
				break

			exit_input = input("Do you want to quit? [y/N]") # asks user if they want to quit
			if exit_input == "y" or exit_input == "Y":
				print("Order Complete.") #closes the loop to end the call
				break

		except ValueError as e:
			print(f"Error: {e}") #fallback for if something goes wrong unexpectedly

def DisplayPizza():
	try:
		crust = pizzaclass.get_crust() #get the crust, the toppings, and the real menu
		toppings = pizzaclass.get_options()
		menu = pizzaclass.get_menu()

		print("Your pizza recipe: ") # print starter line and crust
		print(f"{menu[crust][0]}")
		for item, qty in toppings.items(): # loop through toppings, printing each out in order, along with qty
			print(f"{menu[item][0]}: {qty} x {menu[item][1]}")
	except ValueError as e:
		print(f"Error: {e}") #fallback for if something goes wrong unexpectedly