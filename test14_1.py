n = int(input(""))
if n <= 0:
    print("Invalid number")
else:
    i = 0
    brPol = 0
    brOtr = 0
    br0 = 0
    while i < n:
        b = int(input(""))
        if b > 0:
            brPol += 1
        elif b < 0:
            brOtr += 1
        else:
            br0 += 1
        i += 1
    print("Br polovitelni:", brPol)
    print("Br otricatelni:", brOtr)
    print("Br nuli:", br0)