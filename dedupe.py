#De dupe the list. Try and use filter, map and user defined function. l1=[3,3,4,5,6] output=[3,4,5,6]

l1 = [3,3,4,5,6]

res = set()

def dedupe(item):
    if item not in res:
        res.add(item)
        return True
    else:
        return False
x = list(filter(dedupe,l1))
print(x)