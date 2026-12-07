# Pizza.py
# This is the object definitions for pizza and pizza ingredients
from types import MappingProxyType
class Ingredients:
    def __init__(self):
        raw_items = {
            #| Item # | Category | Measure | Max Quantity |
            #| :--- | :--- | :--- | :--- |
            #| 1a (OR) | Crust - regular | each | 1 |
            #| 1b | Crust - gluten-free | each | 1 |
            #| 2 | Red Sauce | 1/4 cup | 2 |
            #| 3 | Pizza cheese | 1/4 cup | 2 |
            #| 4 | Diced onion | 1/8 cup | 2 |
            #| 5 | Diced green pepper | 1/8 cup | 2 |
            #| 6 | Pepperoni | 2 pieces | 4 |
            #| 7 | Sliced mushroom | 1/8 cup | 2 |
            #| 8 | Diced jalapenos | 1/8 cup | 2 |
            #| 9 | Sardines | each | 4 |
            #| 10 | Pineapple Chunks | 2 pieces | 4 |
            #| 11 | Tofu | 1/4 cup | 2 |
            #| 12 | Ham Chunks | 4 pieces | 4 |
            #| 13 | Dry red pepper | Generous sprinkle | 4 |
            #| 14 | Dried basil | Generous sprinkle | 2 |
            "1a": ("Crust - regular", "each", 1),
            "1b": ("Crust - gluten-free", "each", 1),
            "2":  ("Red Sauce", "1/4 cup", 2),
            "3":  ("Pizza cheese", "1/4 cup", 2),
            "4":  ("Diced onion", "1/8 cup", 2),
            "5":  ("Diced green pepper", "1/8 cup", 2),
            "6":  ("Pepperoni", "2 pieces", 4),
            "7":  ("Sliced mushroom", "1/8 cup", 2),
            "8":  ("Diced jalapenos", "1/8 cup", 2),
            "9":  ("Sardines", "each", 4),
            "10": ("Pineapple Chunks", "2 pieces", 4),
            "11": ("Tofu", "1/4 cup", 2),
            "12": ("Ham Chunks", "4 pieces", 4),
            "13": ("Dry red pepper", "Generous sprinkle", 4),
            "14": ("Dried basil", "Generous sprinkle", 2)
        }
        self._items = MappingProxyType(raw_items) #make this immutable

    def get_ingredients_list(self): #accessor for the true menu
        return self._items

class Pizza:
    def __init__(self):
        self.__crust = "" #crust var
        self.__options = {} #options var
        self.menu = Ingredients().get_ingredients_list() #menu var

    def add_crust(self, crust: str): #selecting a crust
        if crust == "1a" or crust == "1b":
            self.__crust = crust
        else:
            raise ValueError("Invalid crust type")
        return self.__crust + " added to pizza"
    
    def add_option(self, ingredient: str, quantity: int): #adding topping, puts through a battery of verification
        if ingredient not in self.menu.keys() or ingredient in ("1a","1b"):
            raise ValueError("Invalid ingredient")
        if len(self.__options.keys()) >= 7:
            raise ValueError("Maximum number of ingredients reached")
        if (ingredient in self.__options):
            raise ValueError("Ingredient already exists")
        if type(quantity) is not int:
            raise ValueError("Quantity must be an integer")
        max_qty = self.menu[ingredient][2]
        if quantity > max_qty or quantity <= 0:
            raise ValueError("Quantity must be less than or equal to " + str(max_qty) + " and greater than 0")
        self.__options[ingredient] = quantity
        return ingredient + ": " + str(quantity) + " added to pizza"
    def get_menu(self):
        return self.menu

    def get_menu_crusts(self): #accessor for menu crusts only
        menu_crusts = {}
        for item in self.menu.keys():
            if item == "1a" or item == "1b":
                menu_crusts[item] = self.menu[item]
        return menu_crusts

    def get_menu_toppings(self): #accessor for menu toppings only
        menu_toppings = {}
        for item in self.menu.keys():
            if item != "1a" and item != "1b":
                menu_toppings[item] = self.menu[item]
        return menu_toppings

    def get_crust(self): #accessor for current crust
        return self.__crust

    def get_options(self): #accessor for current options
        return self.__options

    def get_pizza(self): #accessor for the whole pizza, unused
        return self.__crust, MappingProxyType(self.__options)