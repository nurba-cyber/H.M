s = input()
result = ""

for ch in s:
  if not ch.isdigit():
    result += ch

print(result)
