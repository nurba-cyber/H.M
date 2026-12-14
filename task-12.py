n1, o, n2 = input().split()

n1 = float(n1)
n2 = float(n2)

if o == '+':
    result = n1 + n2
elif o == '-':
    result = n1 - n2
elif o == '*':
    result = n1 * n2
elif o == '/':
    result = n1 / n2

# Format output as an integer if there is no decimal remainder
if result.is_integer():
    print(int(result))
else:
    print(result)
