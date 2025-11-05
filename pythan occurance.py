try:
    l =[1,2,3,4,5,6]
    i = int(input("enter the endex: "))
    print(l[i])
except:
    print("some error occur")
finally:
    print("i am alwayse exicuted")