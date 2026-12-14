n = int(input(""))
if n < 1 or n > 10:
    print("Invalid number")
else:
    result = 0
    resSum = 0
    brChestno = 0
    k = 1
    while k < 11:
        result = n*k
        print(n," x ", k, " = ", result)
        if result % 2 == 0:
            brChestno += 1
        resSum += result
        k += 1
    print("Broj chetni:",brChestno)
    print("Suma:", resSum)