
def add_two_numbers(num1, num2):
    """
    Adds two numbers together.

    Args:
        num1 (int): The first number.
        num2 (int): The second number.

    Returns:
        int: The sum of the two numbers.
    """
    return num1 + num2

def get_valid_input(prompt_message):
    """
    Prompts the user for input and validates that it is a valid integer.

    Args:
        prompt_message (str): The message to display to the user.

    Returns:
        int: The validated integer input.
    """
    while True:
        try:
            # Fix spacing and use a clear, standard prompt
            user_input = input(f"{prompt_message}: ")
            
            # Input validation and explicit conversion to int
            return int(user_input)
        except ValueError:
            # Proper error handling
            print("\n🚨 Invalid input! Please enter a whole number (integer).")

def main():
    """
    Main function to run the addition program.
    """
    print("\n--- Simple Integer Adder Program ---")
    
    # 1. Get validated inputs using descriptive variable names
    first_number = get_valid_input("Enter the first number")
    second_number = get_valid_input("Enter the second number")
    
    # 2. Call the function with improved name
    sum_result = add_two_numbers(first_number, second_number)
    
    # 3. Print the result with clear output
    print(f"\n✅ The sum of {first_number} and {second_number} is: {sum_result}")

# Call the main function to run the program
if __name__ == "__main__":
    main()