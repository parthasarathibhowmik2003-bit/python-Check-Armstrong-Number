n = int(input("Enter a number: "))
order = len(str(n))
temp = n
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** order
    temp //= 10

if sum == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
