names=["Alice","Bob","Charlie","Alice","Bob"]

def remove_dup(names):
    unique={}
    for name in names:
        if name not in unique:
            unique[name]=True
    return list(unique.keys())
        
print(remove_dup(names))
