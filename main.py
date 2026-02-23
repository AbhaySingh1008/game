import random
n = random.randint(1,100)
a = -1
guesses = 0
while(a!=n):
    guesses +=1
    a = int(input("enter the number: "))
    if(a>n):
        print("lower no please")
    else:
        print("higher no please")  

print(f"you have gassed the number correctly in {guesses} attempt")         