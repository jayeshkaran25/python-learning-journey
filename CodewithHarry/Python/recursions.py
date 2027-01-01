#Recrursion: A function that  calls itself is called  recursion
#For example: Factorials

def factorial(n):
    if (n==0 or n==1):
        return 1
    else:
        return n * factorial(n-1) #Here, the function 'factorial' is being called  inside itself.

print(factorial(5)) #Output is 120

#How it works:
'''
When n = 5, if condition is  not satisified so it goes to else and  returns:
5 * factorial(4), now n = 4
again, if not satisfied so it  will again go to else, and give:
5 * 4 * factorial(3)
similarly this  process will keep runnning  until n = 1, meaning that  the if condition is now finally satisified and  it will return 1.
the final  calculation  would be 5*4*3*2*1 = 120.
'''


#Fibonacci  series:
# ===== FIBONACCI USING RECURSION =====
#
# Each number is the sum of the two numbers before it:
# position:  0  1  2  3  4  5
# value:     0  1  1  2  3  5
#
# fib(a-1) is NOT the same as a-1.
# It means "run the function again with a-1 and wait for the answer".
#
# WHERE DO fib(1) AND fib(0) COME FROM?
# When a = 2:  fib(2-1) + fib(2-2)  =  fib(1) + fib(0)
# These two are BASE CASES. They return a number directly
# and don't call anything else, so the recursion stops.
#
# ===== ORDER OF EXECUTION FOR fib(4) =====
# Follow the steps [1] to [9]. The LEFT side, fib(a-1),
# is fully solved before the RIGHT side, fib(a-2), starts.
#
# [1] fib(4)
#  ├── [2] fib(3)
#  │    ├── [3] fib(2)
#  │    │    ├── [4] fib(1) → 1
#  │    │    └── [5] fib(0) → 0
#  │    │        so fib(2) = 1 + 0 = 1
#  │    └── [6] fib(1) → 1
#  │        so fib(3) = 1 + 1 = 2
#  └── [7] fib(2)
#       ├── [8] fib(1) → 1
#       └── [9] fib(0) → 0
#           so fib(2) = 1 + 0 = 1
#   so fib(4) = 2 + 1 = 3
#
# Calls go DOWN the tree, answers come back UP.

def fib(a):
    if a == 0:          # base case
        return 0
    elif a == 1:        # base case
        return 1
    else:               # recursive case
        return fib(a-1) + fib(a-2)

print(fib(4))   # 3