arr = [10, 20, 30, 40, 50]
is_sorted = True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        is_sorted= False
        break
    
        

if is_sorted ==True:
   print("array is sorted")    

else:
    print("array is not sorted")      