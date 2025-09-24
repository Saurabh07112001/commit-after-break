def function2(list1):
    count=0
    for i,name in enumerate(list1):
        if i % 2 != 0:
            print(f'index {i},{name}')
            count+=int(name)
    print(f"the sum is {count} ")

l=list(input("enter the list").split(','))
function2(l)