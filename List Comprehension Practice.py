num1 = [1, 2, 3, 4, 5]
num2 = [6, 7, 8, 9, 10]
result = [x + y for x, y in zip(num1, num2)]
print("Addition of two lists:", result)