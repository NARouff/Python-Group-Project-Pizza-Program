# Team Pizza Program — Documentation

**Team #4 Members:** Hudhaifa Bakaye, Nova Rouff, Ethan, Micah Daley  
**Course:** IS280 — Python Programming  

---

## 1. Analysis

### Problem Statement
Build an interactive Python console application that simulates placing a custom pizza order. Users select a crust, optional red sauce, and toppings in the exact order they should be placed on the pizza, specifying valid quantities for each item. After the user finishes or reaches the ingredient cap, the program outputs a formatted pizza recipe and cooking instructions for the chef to follow.

### Functional Requirements
- **Ingredient Selection & Order:** Present all 14 specified ingredient categories and preserve the exact order chosen by the user.
- **Quantity Validation:** Prompt for quantities strictly within each ingredient's permitted range and measure.
- **8-Ingredient Maximum:** Enforce a strict limit of 8 total ingredients per pizza, including crust, sauce, and cheese.
- **Continue/Finished Prompt:** Ask the user whether to continue or finish after each topping is added.
- **Error Handling:** Reject invalid menu choices or out-of-range inputs with clear error messages and re-prompt without crashing.
- **Recipe & Cooking Instructions:** Print the final ordered ingredient list with chosen amounts and explicitly include cooking instructions so the pizza is baked properly.

### Permitted Ingredients & Limits
| Item # | Category | Measure | Max Quantity |
| :--- | :--- | :--- | :--- |
| 1a | Crust - regular | each | 1 |
| 1b | Crust - gluten-free | each | 1 |
| 2 | Red Sauce | 1/4 cup | 2 |
| 3 | Pizza cheese | 1/4 cup | 2 |
| 4 | Diced onion | 1/8 cup | 2 |
| 5 | Diced green pepper | 1/8 cup | 2 |
| 6 | Pepperoni | 2 pieces | 4 |
| 7 | Sliced mushroom | 1/8 cup | 2 |
| 8 | Diced jalapenos | 1/8 cup | 2 |
| 9 | Sardines | each | 4 |
| 10 | Pineapple Chunks | 2 pieces | 4 |
| 11 | Tofu | 1/4 cup | 2 |
| 12 | Ham Chunks | 4 pieces | 4 |
| 13 | Dry red pepper | Generous sprinkle | 4 |
| 14 | Dried basil | Generous sprinkle | 2 |

---

## 2. Design

### Module Architecture
- **`Pizza.py`:** Defines the `Ingredients` and `Pizza` classes to store ingredient metadata (name, unit measure, max quantity) and maintain the ordered list of selected items on a `Pizza` instance.
- **`OrderPizza.py`:** Drives the interactive console prompts, initializes the static ingredients list, enforces the 8-ingredient limit, handles invalid input validation, and calls recipe formatting.
- **`main.py`:** Entry-point runner that executes `OrderPizza` to run and test the ordering workflow.

### Data Structures
- **Lists:** Store the static catalog of available ingredients and preserve the sequential order of selected ingredients on the pizza.
- **Dictionaries / Objects:** Map menu option letters to ingredient items and quantity choices for quick lookup and input validation.

### Program Workflow
1. Display crust options (`regular` or `gluten-free`) and record the user's choice (counts as ingredient #1).
2. Display sauce options (`red sauce` or `no red sauce`); if selected, prompt for quantity (`1/4 cup` or `1/2 cup`) and record (counts as ingredient #2).
3. Loop while total ingredients `< 8` and toppings remain:
   - Display remaining toppings; validate user selection.
   - Display permitted amounts for that topping; validate user selection.
   - Append `(ingredient, amount)` to the pizza in order and remove it from remaining options.
   - If total ingredients reaches `8`, notify the user and exit the loop.
   - Otherwise, ask whether to `continue` or `finished`.
4. Print the formatted pizza recipe in exact placement order followed by cooking instructions.

---

## 3. Coding
*(To be finalized after team code modules are merged into `main`.)*

---

## 4. Testing & Screen Captures

| Test Case | Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| TC-01 | Standard order (regular crust, 1/2 cup red sauce, pepperoni, dried basil) | Prints accurate recipe in order + cooking instructions | Pending |
| TC-02 | Maximum limit test (select 8 total ingredients) | Automatically stops at 8 items and prints recipe | Pending |
| TC-03 | Invalid menu input (letters/numbers out of range, blank input) | Displays error message and re-prompts without crashing | Pending |
| TC-04 | Edge case (gluten-free crust, no red sauce, early finish) | Omits sauce, preserves count accurately, prints recipe | Pending |

*(Attach terminal screenshots for TC-01 through TC-04 here once code testing is complete.)*
