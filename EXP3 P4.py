def remove(s, n):
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a
s = input("Enter a string: ")
n = int(input("Enter the index to remove: "))
print(remove(s, n))
