def mergeSort(arr):
    if(len(arr)<=1):
        return arr
    mid = len(arr)//2
    left = arr[:mid]
    left = mergeSort(left)
    right = arr[mid:]
    right = mergeSort(right)
    #print(left, right)
    j=0
    i=0
    result =[]
    while i<len(left) and j<len(right):
        if left[i]< right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1
    result.extend(left[i:])
    result.extend(right[j:])
    return (result)

arr = [10, 30, 5, 7, 25, 20]
print("Before Sorting:", arr)
print("After Sorting:",mergeSort(arr))