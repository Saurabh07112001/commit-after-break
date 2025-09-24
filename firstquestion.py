def first(num,a):
    digit=0
    for i in range(len(num)):
        if (num[i]==a):
            digit+=1
    if digit > 0:
        print(f'the occurence of a is {digit}')
    else:
        print("number not found")
num=input("enter the number")
a=input("Enter the digit that you want to check ")
first(num,a)

