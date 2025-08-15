def zellers_congruence(q, m, K, J):
    # Zeller's congruence formula
    if m < 3:
        m += 12
        K -= 1
    h = (q + ((13 * (m + 1)) // 5) + K + (K // 4) + (J // 4) - (2 * J)) % 7
    
    # Translate to the day of the week
    d = ((h + 5) % 7) + 1
    
    return d

def main():
    print("=== Day-of-the-Week Calculator ===")
    print("This program computes the day of the week for a particular calendar date.")
    
    # Input from the user
    q = int(input("What day of the month is it (1-31)?\n    > You selected q = "))
    m = int(input("What month is it (1-12)?\n    > You selected m = "))
    year = int(input("What year is it?\n    > You have selected K = "))
    
    # Calculate K and J based on the year
    K = year % 100
    J = year // 100
    
    # Handle January and February representation
    if m == 1 or m == 2:
        m += 12
        K -= 1
    
    # Calculate the day of the week
    day_of_week = zellers_congruence(q, m, K, J)
    
    # Print the result
    days_of_week_names = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    print(f"\nThe day on {m-12}/{q}/{year} is {days_of_week_names[day_of_week]}.")

if __name__ == "__main__":
    main()
