print("All Substrings Program")
s = input("Enter string : ")
n = len(s)
i = 0
print("Substrings are:")
while i < n:
    j = i
    while j < n:
        k = i
        sub = ""
        while k <= j:
            sub = sub + s[k]
            k = k + 1
        print(sub)
        j = j + 1
    i = i + 1
count = 0
for x in range(n):
    for y in range(x, n):
        count = count + 1
print("Total substrings:", count)

