l1 = [3,3,4,5,6,6]
res = set()

def unique(val):
    if val in res:
        return True
    else:
        res.add(val)
        return False
x=list(filter(unique,l1))
print(x)