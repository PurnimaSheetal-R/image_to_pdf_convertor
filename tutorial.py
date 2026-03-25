def greet():
    print("Hello")
greet()
#funtion with arguments
def greet(name):
    print("Hello",name)
greet("Deepak")    
#function with return value
def add(a,b):
    return a+b
result =add(10,20)
print(result)
#multiple return paths
def check_pass(marks):
    if marks >=40:
        return "pass" 
    else:
        return "Fail"
print(check_pass(36))  

def power(base,exp=2):
    return base**exp
print(power(5))
print(power(5,1))

def square(n):
    return n*n
def cube(n):
    return square(n)*n
print(cube(3))

def square(n):
    return n*n
print(square(5))

def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return True
    return False
print(is_prime(4))
print(is_prime(7))    
    
def find_max(a,b):
    if a>b:
        return a
    return b
print(find_max(10,40))   

def count_vowels(text):
    vowels="aeiouAEIOU"
    count=0
    for char in text:
        if char in vowels:
            count+=1
    return count
print(count_vowels("python programming"))        