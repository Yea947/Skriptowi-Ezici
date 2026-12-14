n = int(input(""))
if n < 1:
    print("Invalid number")
else:
    sum = 0
    sumChetni = 0
    Proizwedenie = 1
    i = 1
    while i <= n:
        sum += i
        if i % 2 == 0:
            sumChetni += i
        Proizwedenie *= i
        i+= 1
    print("Sum:",sum)
    print("Sum na chetnite:",sumChetni)
    print("Proizwedenie:",Proizwedenie)