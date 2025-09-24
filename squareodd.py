 #Square only the odd indexed values

def third(list1):
    for i in range(len(list1)):
        if i %2 !=0:
            list1[i]**=2
    3,4,5,print(list1)

l1=list(input("Enter the list elements").split(","))
list1= list(map(int,l1))
third(list1)
