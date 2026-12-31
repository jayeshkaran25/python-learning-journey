#Recrursion: A function that  calls itself is called  recursion
#For example: Factorials

def factorial(n):
    if (n==0 or n==1):
        return 1
    else:
        return n * factorial(n-1) #Here, the function 'factorial' is being called  inside itself.

print(factorial(5)) #Output is 120

#How it works:
'''When n = 5, if condition is  not satisified so it goes to else and  returns:
5 * factorial(4), now n = 4
again, if not satisfied so it  will again go to else, and give:
5 * 4 * factorial(3)
similarly this  process will keep runnning  until n = 1, meaning that  the if condition is now finally satisified and  it will return 1.
the final  calculation  would be 5*4*3*2*1 = 120.
'''