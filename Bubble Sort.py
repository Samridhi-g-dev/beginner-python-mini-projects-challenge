def Bubble(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                a = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = a

    arr2 = arr
    return arr2

# Example:
array = [198,3,7,70,699,100,20,-14,50,0,50,201,-100]
print(Bubble(array))