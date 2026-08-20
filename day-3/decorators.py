def validate_inp(my_func):
    def my_wrap(n):
        if n<=0:
            print("Enter a positive number")
            return      
        return my_func(n)
    return my_wrap

@validate_inp
def isprime(n):
  if n <2:
    return False
  for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
  return True
num=int(input("Enter the number"))
print(isprime(num))




import time
def timer(function):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = function(*args, **kwargs)
        end = time.time()
        print("Time taken: %.3f "%(end - start))
        return result
    return wrapper


#fizzbuzz with decorators
@timer
def fizzbuzz(n):
    for i in range(1, n + 1):
        if i % 5 == 0 & i%3==0:
            print("FizzBuzz")

        elif i % 3 == 0:
            print("Fizz")

        elif i % 5 == 0:
            print("Buzz")

        else:
            print(i)
num2=int(input("Enter the number"))
fizzbuzz(num2)




def logger(function):
    def wrapper(*args, **kwargs):
        print("Function name:", function.__name__)
        print("Arguments:", args)
        res = function(*args, **kwargs)
        return res
    return wrapper

@logger
def ispalindrome(text):
    return text == text[::-1]

string = input("Enter the string: ")
result = ispalindrome(string)
print(result)
