n = int(input(""))
if n == 0:
    print("Nqma ocenki")
else:
    sum = 0
    br = 0
    brOtl = 0
    while n != 0:
        if n < 2 or n > 6:
            print("Invalid ocenka")
        else:
            br += 1
            sum += n
            if n == 6:
                brOtl += 1
        n = int(input(""))
    sredenUspeh = sum/br
    sredenUspeh = round(sredenUspeh,2)
    print("sredenUspeh:",sredenUspeh)
    print("br Otlichni:",brOtl)
    