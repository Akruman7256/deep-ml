def binary_search_closest(arr, target):
    # arr is sorted in non-decreasing order
    # return an integer index (or -1 for empty arr)
    if not arr:
        return -1

    
    low = 0
    length = len(arr)
    high = length-1

    while low<high:
        mid = (low+high)//2
        if target==arr[mid]:
            return mid
        elif arr[mid]<target:
            low = mid+1
        else:
            high = mid-1
    
    if high<0:
        return low
    if low>=length:
        return high

    d_low = arr[low] - target
    d_high = target - arr[high]

    return high if d_high<=d_low else low
