num = int(input("What number do you want to power "))
orgnum = num
sqr =  int(input("How many times do you want to power it by "))
start = 1
while start != sqr:
    num = num*orgnum
    start += 1
print(f"{orgnum} to the power of {sqr} is {num}")