# Python compound interest calculator


# principle = 0     dont necessarily need to initial to 0 here
# rate = 0
# time = 0


while True:
    principal = float(input("Enter the principle amount: "))
    if principal < 0:
        print("Principle cant be less than zero")
    else:
        break

while True:
    rate = float(input("Enter the interest rate: "))
    if rate < 0:
        print("Interest rate can't be less than zero")
    else:
        break

while True:
    time = int(input("Enter the time in years: "))
    if time < 0:
        print("Time can't be less than zero")
    else:
        break

total = principal * pow((1 + rate / 100), time)
print(f"Balance after {time} year/s: ${total:.2f}")

