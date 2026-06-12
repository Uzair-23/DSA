orders=["Biryani","butter chicken",'tikka','butter chicken','tikka']

def count(orders):
    freq={}
    for dish in orders:
        if dish in freq:
            freq[dish]=freq[dish] + 1
            
        else:
            freq[dish]=1
        
    return freq
    
result=count(orders)
print(result)