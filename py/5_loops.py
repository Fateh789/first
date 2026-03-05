x = 10
y = 3


print(x * y)


# create multiplication table generator
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()