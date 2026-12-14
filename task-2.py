text = input().lower()
con = "bcdfghjklmnpqrstvwxyz"

count = 0
for c in text:
    if c in con:
        count += 1

print("Consonants=", count)
