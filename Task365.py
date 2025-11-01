s = input()
res = s[0]
for ch in s[1:]:
    if ch.isupper():
        res += ' ' + ch
    else:
        res += ch
print(res)
