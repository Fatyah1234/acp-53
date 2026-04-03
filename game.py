n = int(input("Enter number: "))
if n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) == 0:
    print("Yes, it is a power of 8")
else:
    print("No, it is not a power of 8")