a0 = 1
a1 = 2
for n in range(1, 11):
    a_next = 3 * a1 - 2
print(f"a{n+1} = {a_next}")
a0 = a1
a1 = a_next
