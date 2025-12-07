#Merge Sort

list = [97,92,9.08,99,95,0.9,9,9999999999,90,15,27.5,96.9,999,999999,79,69,89]

def merge_sort(list):
    if len(list) > 1:
        mid = len(list)  // 2
        left = list[:mid]
        right = list[mid:]
        # print(left)
        # print(right)
        merge_sort(left)
        merge_sort(right)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                list[k] = left[i]
                i += 1
            else:
                list[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            list[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            list[k] = right[j]
            j += 1
            k += 1
merge_sort(list)
print(list)
