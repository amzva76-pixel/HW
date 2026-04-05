def check_age():
    try:
    
        user_input = input("Please enter your age: ")
        
        
        age = int(user_input)

    
        if age < 0 or age > 150:
            raise ValueError("That doesn't look like a valid age.")

    
        if age % 2 == 0:
            print(f"Your age ({age}) is an EVEN number.")
        else:
            print(f"Your age ({age}) is an ODD number.")

    except ValueError as e:
        
        print(f"Invalid Input: {e}. Please enter a whole number.")
    except Exception as e:
    
        print(f"An unexpected error occurred: {e}")
if __name__ == "__main__":
    check_age()