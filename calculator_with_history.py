HISTORY_FILE = "history.txt"

def show_history():
    file = open(HISTORY_FILE,'r')
    lines = file.readlines()
    if len(lines) == 0:
        print("No history available.")
    else:
        for line in reversed(lines):
            print(line.strip())
            file.close()


            def clear_history():
                file = open(HISTORY_FILE, 'w')
                file.close()
                print("History cleared.")
 

            def save_to_history(equation, result):
                file = open(HISTORY_FILE, 'a')
                file.write(equation + "=" + str(result) +"\n")
                file.close()


            def calculate(user_input):
                parts = user_input.split()
                if len(parts) != 3:
                    print("Invalid input. Please enter two numbers and an operator (+, -, *, /).")
                    return
                
                num1 = float(parts[0])
                operator = parts[1]
                num2 = float(parts[2])

                if operator == "+":
                    result = num1 + num2
                elif operator == "-":
                    result = num1 - num2
                elif operator == "*":
                    result = num1 * num2
                elif operator == "/":
                    if num2 == 0:
                        print("Error: Division by zero.")
                        return
                    result = num1 / num2
                else:
                        print("Invalid operator. Please enter +, -, *, or /.")
                        return

                if int(result) == result:
                    result = int(result)
                    print(f"The result is: {result}")
                    save_to_history(user_input, result)


            def main():
             print('--Simple Calculator(type history,clear or exit)')
            while True:
                user_input = input("Enter two numbers and an operator (+, -, *, /) or 'exit' to quit: ").split().lower()
                if user_input == "exit":
                    print("Thank you for using the calculator. Have a great day!")
                    break
                elif user_input == "history":
                    show_history()
                elif user_input == "clear":
                    clear_history()
                else:
                    calculate(user_input)


    