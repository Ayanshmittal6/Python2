td = {'colding':2,'is':2,'his':2,'for':2,'fist':1}
print(td)
k = 2
res=0
for k1 in td :
    if td[k1] == k:
        res=res+1
print("frequensy of k is:"+str(res))