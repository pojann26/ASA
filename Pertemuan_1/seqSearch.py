def seqSearch(arr, target):
    n = len(arr)
    for i in range(n):
        if arr[i] == target:
            return i
    return -1
    
data = [1,2,3,4,5]
hasil = seqSearch(data,3)
print(f"data ditemukan di index ke: {hasil}")