def fibonacci(f):
    if(f(0)==0 or f(1)==1):
        return 1
    elif(f(2)== f(1)+ f(0)):
     return 2
    else:
      return  f(n) == (n-1) + (n-2)
    
print(fibonacci(2))