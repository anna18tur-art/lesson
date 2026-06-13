age = int(input())
if age >= 18:
    print("Повнолітня")
else:
    print("Неповнолітня")

num1 = float(input())
num2 = float(input())
operation = input()

if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Помилка: ділення на нуль")