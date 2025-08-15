def get_toppings():
    """
    Prompt the user for pizza toppings until the user enters a blank line.
    Each line of user input is considered a topping. Returns a list of toppings
    the user entered (not including the blank line).
    """
    toppings = []
    while True:
        topping = input("Enter a name: ").strip()
        if not topping:
            break
        toppings.append(topping)
    return toppings

def is_vegetarian(topping):
    """
    Takes a string holding a topping. Returns True if the last word of the string
    contains 'V' (in lower or uppercase), otherwise returns False.
    """
    words = topping.split()
    last_word = words[-1].lower()  # Convert to lowercase for comparison
    return 'v' in last_word

def main():
    # Get list of toppings from user
    toppings = get_toppings()
    
    # Determine number of vegetarian toppings
    vegetarian_count = sum(1 for topping in toppings if is_vegetarian(topping))
    
    # Check if all toppings are vegetarian
    if vegetarian_count == len(toppings):
        print("Pizza is vegetarian")
    else:
        print("Pizza is not vegetarian")
    print(f"Pizza has {vegetarian_count} vegetarian toppings")

if __name__ == "__main__":
    main()