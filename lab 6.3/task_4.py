def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

n = int(input("Enter a number to find the sum of first n numbers: "))

result = sum_to_n(n)
print(f"The sum of the first {n} numbers is: {result}")
