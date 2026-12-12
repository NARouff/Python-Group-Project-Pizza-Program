# demo runner for pizza ordering program, used to test the program
import OrderPizza as o;
import Pizza as p;
# welcome user
print("Welcome to Pizza System!") # greet user
#create the pizza object
pizza = p.Pizza()
#calls the functions to run the program
o.ChooseCrust(pizza)
o.ChooseOptions(pizza)
o.DisplayPizza(pizza)