def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    type = seed_type.capitalize()

    if unit == "packets":
        print(type + " seeds:" + str(quantity) + " packets available")
    elif unit == "grams":
        print(type + " seeds:" + str(quantity) + " grams total")
    elif unit == "area":
        print(type + " seeds:covers " + str(quantity) + " square meters")
    else:
        print("Unknown unit type")
