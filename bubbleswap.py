#list = [156,52,765,13,445]
list = ["ball","dog","apple","xylophone","racecar"]
print(list)


"""for i in range(len(list)-1):
    for j in range(len(list)-1-i):
        if list[j] > list[j+1]:
            t = list[j+1]
            list[j+1] = list[j]
            list[j] = t"""
    


#print(list)

x = len(list)

def bsort(l,n):
    if n ==1:
        #print(l) 
        return l
    
    else:
        for j in range(n-1):
            if l[j] > l[j+1]:
                t = l[j+1]
                l[j+1] = l[j]
                l[j] = t
        
        return bsort(l,n-1)




print(bsort(list,x))