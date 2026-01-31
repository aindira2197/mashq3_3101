# 15
x = input()
if x in letters:
    letters.pop(letters.index(x))

# 16
nums = [1, 2, 3, 4, 5, 6]
for x in nums[:]:
    if x % 2 == 0:
        nums.remove(x)

# 17
lst = lst[1:]

# 18
last = lst[-1]
lst = lst[:-1]
print(last)

# 19
x = letters[1]
letters = letters[:1] + letters[2:]
print(x)

# 20
i = int(input())
lst = lst[:i] + lst[i+1:]
