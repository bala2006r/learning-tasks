def find_min(numbers):
    
    return min(numbers)
    
def find_max(*numbers):
    
    return max(*numbers)
    
def find_avg(numbers):
    
    return sum(numbers)/len(numbers)
    
def isprime(n,**details):
    if n <2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def ispalindrome(str):
    return str==str[::-1]

#test inp
numbers=[10,20,30,40,50]
prime_chk=15
palindrome_chk="madam"
print(find_min(numbers))
print(find_max(numbers))
print(find_avg(numbers))
print(isprime(prime_chk,name="bala"))
print(ispalindrome(palindrome_chk))

#2.Lambda Refractoring

calc_avg=lambda x:sum(x)/len(x)
is_palin=lambda x:x==x[::-1]
find_min_max=lambda num:(min(num),max(num))

print(calc_avg([1,2,3]))
print(is_palin("madam"))
print(find_min_max([10,20,30,40]))

#3.Map&filter
lst=[1,2,3,4,5,6,7,8,9,10]
result=list(filter(lambda x:x%2!=0,map(lambda x:x**2,lst)))
print(result)





