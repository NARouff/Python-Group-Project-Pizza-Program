# recipe.py
# Turns an ordered pizza selection into a formatted recipe with cooking instructions.

DEFAULT_MENU = {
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
    "14": ("Dried basil", "Generous sprinkle", 2),
}


def _format_amount(quantity: int, measure: str) -> str:
    """Formats a quantity and measure into readable recipe text."""
    if measure == "each":
        return f"{quantity} each" if quantity != 1 else "1"
    return f"{quantity} x {measure}" if quantity != 1 else measure


def build_recipe(order_items: list, menu: dict = DEFAULT_MENU) -> str:
    """
    Takes an ordered list of (code, quantity) tuples (or dicts with 'code' and 'quantity')
    and returns a complete recipe string in the exact order selected.
    """
    lines = []
    lines.append("=" * 54)
    lines.append("PIZZA RECIPE")
    lines.append("=" * 54)

    if not order_items:
        lines.append("\nNo ingredients were ordered.")
        lines.append("=" * 54)
        return "\n".join(lines)

    normalized_order = []
    for entry in order_items:
        if isinstance(entry, dict):
            code = entry["code"]
            qty = entry["quantity"]
        else:
            code, qty = entry

        if code not in menu:
            raise KeyError(f"Unknown ingredient code: '{code}'")

        name, measure, _ = menu[code]
        normalized_order.append((code, name, measure, qty))

    # 1. Ordered Ingredient List
    lines.append("\nIngredients (in order added):")
    for idx in range(len(normalized_order)):
        _, name, measure, qty = normalized_order[idx]
        amount_str = _format_amount(qty, measure)
        lines.append(f"  {idx + 1}. {amount_str} {name}")

    # 2. Step-by-Step Assembly & Cooking Instructions
    lines.append("\nCooking Instructions:")
    lines.append("  1. Preheat your oven to 425°F (220°C) and line a baking sheet or pizza stone.")

    step_num = 2
    for _, name, measure, qty in normalized_order:
        amount_str = _format_amount(qty, measure)
        if "crust" in name.lower():
            lines.append(f"  {step_num}. Place {amount_str} {name} onto the prepared baking sheet or stone.")
        elif "sauce" in name.lower():
            lines.append(f"  {step_num}. Spread {amount_str} of {name} evenly over the crust.")
        else:
            lines.append(f"  {step_num}. Add {amount_str} of {name} in order.")
        step_num += 1

    lines.append(
        f"  {step_num}. Bake in the preheated oven for 12–15 minutes until the crust is golden brown "
        f"and the toppings are cooked through."
    )
    step_num += 1
    lines.append(
        f"  {step_num}. Remove from the oven, let rest for 3–5 minutes, slice, and serve."
    )
    lines.append("=" * 54)

    return "\n".join(lines)


def print_recipe(order_items: list, menu: dict = DEFAULT_MENU) -> str:
    """Builds, prints, and returns the formatted recipe."""
    recipe_text = build_recipe(order_items, menu)
    print(recipe_text)
    return recipe_text


... (9 lines left)
