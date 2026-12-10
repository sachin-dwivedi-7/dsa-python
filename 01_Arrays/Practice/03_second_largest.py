arr = [12, 35, 8, 49, 21]
largest =arr[0]
second_largest = None

for n in arr:
    if n>largest:
        
        second_largest=largest
        largest=n

    else:
        if second_largest is None and n>second_largest:
            second_largest=n

if second_largest is None:
        print("No second largest element")        
else:
        print(second_largest)
  