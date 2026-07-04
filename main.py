# कपिल कुशवाहा का पहला पायथन प्रोग्राम
# My First Python Program

def greet_user():
    print("Hello, World!")
    print("Welcome to my Python learning journey.")

def simple_calculator():
    print("\n--- Simple Calculator ---")
    num1 = 10
    num2 = 5
    
    # बुनियादी गणित (Basic Math Operations)
    addition = num1 + num2
    subtraction = num1 - num2
    
    print(f"Number 1: {num1}")
    print(f"Number 2: {num2}")
    print(f"Addition (जोड़): {addition}")
    print(f"Subtraction (घटाना): {subtraction}")

# प्रोग्राम को रन करना (Running the code)
if __name__ == "__main__":
    greet_user()
    simple_calculator()
