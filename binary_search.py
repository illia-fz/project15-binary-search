def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

if __name__ == '__main__':
    data = sorted([int(x) for x in input('Enter sorted numbers separated by space: ').split()])
    target = int(input('Enter target: '))
    idx = binary_search(data, target)
    if idx != -1:
        print(f'Found at index {idx}')
    else:
(print('Not found')
