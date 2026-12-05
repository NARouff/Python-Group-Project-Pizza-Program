# OrderPizza.py
# This program takes user input for pizza toppings and quantities and outputs a recipe
# i changed pizza to p because pizza might be used for the other class? idk
import Pizza as p;
# import the lists from Pizza.py bc for some reason it was giving me issues otherwise
from Pizza import crusts
from Pizza import toppings

# create empty list for chosen ingredients
chosen = []

'''
This lists all crusts in the crusts list in Pizza.py
crustOpts variable is setting the item numbers in the crusts list to possible input values.
If crustSel (input) matches one of the crustOpts, it adds it to the 'chosen' list which can be used to track chosen ingredients.
If crustSel does not match anything, it asks again without adding. Need to get some error or smth here.
'''

def chooseCrust():
	p.display_crust()
	crustOpts = [Ingredients.item_number for Ingredients in crusts]
	crustSel = ""
	while crustSel not in crustOpts:
		crustSel = input("Choose your crust type: ").strip().lower()
		matchedCrust = next(
			(item for item in crusts if item.item_number.lower() == crustSel), 
			None
		)
		if matchedCrust:
			chosen.append(matchedCrust.item_number)
			print(chosen)

'''
This lists all toppings in the toppings list in Pizza.py
topOpts variable is setting the item numbers in the toppings list to possible input values.
If topSel matches one of the topOpts, it adds it to the 'chosen' list which can be used to track chosen ingredients.
If topSel does not match anything, it asks again without adding. Need to get some error or smth here.
'''

def chooseToppings():
	p.display_toppings()
	topOpts = [Ingredients.item_number for Ingredients in toppings]
	topSel = ""
	while topSel not in topOpts:
		topSel = input("Choose your Toppings: ").strip().lower()
		matchedTops = next(
			(item for item in toppings if item.item_number.lower() == topSel), 
			None
		)
		if matchedTops:
			chosen.append(matchedTops.item_number)
			print(chosen)
