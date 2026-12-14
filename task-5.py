s = input()
counts = {}
for ch in s:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1
for ch in s:
    if counts[ch] == 1:
        print(ch)  
        break
