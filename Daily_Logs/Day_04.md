# Day 04 – Python Learning Journey 🐍
Today is a very productive day as i have  to complete a lots of topics and i am doing them one by one. Right now, i just completted recursions and i took a bit  of time  to understand it as it was my first time understanding that concept every.  

# What I learned today:
- Docstrings
- Recursions

# The fibonacci series using recursion.
I used two examples to help understand the concept  of recursion. One was to calculate the  factorial of a number, it helped me to understand the basicc  working  order of a recursion. Then there was the fibonacci series, this I took a lot of time to understand, and i did eventually. 
- It helped me to understand that in the fibonacci series. If we have to calculate the output for a number a, then it is not just the addition  of (a-1) and (a-2). It actually is the sum of the numbers at (a-1)nth position and  (a-2)th position. For  better understanding, here is an example given by claude  to understand this concept:

**Fibonacci using recursion**

Each number is the sum of the two numbers before it.

```
position:  0  1  2  3  4  5
value:     0  1  1  2  3  5
```

`fib(a-1)` is not the same as `a-1`. It means "run the function again with a-1 and wait for the answer".

**Where do fib(1) and fib(0) come from?**

When `a = 2`, `fib(2-1) + fib(2-2)` becomes `fib(1) + fib(0)`. These are the base cases. They return a number directly and don't call anything else, so the recursion stops.

**Order of execution for fib(4)**

Follow steps [1] to [9]. The left side, `fib(a-1)`, is fully solved before the right side, `fib(a-2)`, starts.

```
[1] fib(4)
 ├── [2] fib(3)
 │    ├── [3] fib(2)
 │    │    ├── [4] fib(1) → 1
 │    │    └── [5] fib(0) → 0
 │    │        so fib(2) = 1 + 0 = 1
 │    └── [6] fib(1) → 1
 │        so fib(3) = 1 + 1 = 2
 └── [7] fib(2)
      ├── [8] fib(1) → 1
      └── [9] fib(0) → 0
          so fib(2) = 1 + 0 = 1
  so fib(4) = 2 + 1 = 3
```

Calls go down the tree, and answers come back up.

**Code**

```python
def fib(a):
    if a == 0:
        return 0
    elif a == 1:
        return 1
    else:
        return fib(a-1) + fib(a-2)

print(fib(4))
```

Output: `3`

**Recursions:** [Here is some code I wrote to understand/practice this topic](../CodewithHarry/Python/f-strings.py)
