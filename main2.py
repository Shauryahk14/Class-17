#using keywords pass, continue, break
for i in range(1,11,1):
    if i% 3==0:
        print("divisible by 3")
    elif i% 5==0:
        print("divisible by 5")
    elif i% 10==0:
        pass
    else:
        print(i)