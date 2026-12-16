import random
def bubble_sort(arr):
    # idea : use 2 pass, 1 pass to iterate from 0 to n-1
    # second pass is used to check every elemnt from 0 -> n - i - 1
    # we compare adjacent elements, if arr[i] > arr[i+1], swap arr[i] with arr[i+1]
    for i in range(len(arr)-1):
        #second pass
        # if in a pass there is no swap, return arr because no 2 adjacent elements 
        # conflict with the order
        flag = 0
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                flag = 1
        # if no swap -> return 
        if flag == 0:
            return arr

    return arr

def merge_sort(arr):
    if len(arr) <= 1 :
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    ans = merge(left, right)
    return ans 

def merge(left, right):
    if len(left) == 0:
        return right
    if len(right) == 0:
        return left
    res = []

    i = 0
    j = 0
    # compare left[i] voi right[j]
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    while i < len(left):
        res.append(left[i])
        i += 1
    while j < len(right):
        res.append(right[j])
        j += 1

    return res

def partition(arr, l, r):
    pivot = random.randint(l, r)
    arr[l], arr[pivot] = arr[pivot], arr[l]
    start = l+1
    end = r
    while True:
        while start <= r and arr[start] < arr[l]:
            start += 1
        while end >= l and arr[end] > arr[l]:
            end -= 1
        if start >= end:
            break
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1
    arr[l], arr[end] = arr[end], arr[l]
    
    return end


def quick_sort(arr, l = 0, r = None):
    if r is None:
        r = len(arr) - 1
    if l >= r:
        return arr
    pivot = partition(arr, l, r)
    quick_sort(arr, l, pivot-1)
    quick_sort(arr, pivot+1, r)

    return arr

def heapify(arr):
    for i in range(len(arr) - 1, -1, -1):
        while i < len(arr)//2:
            left_child = 2*i+1
            right_child = 2*i+2
            
            smaller = 2*i+1
            if 2*i + 2 < len(arr):
                if arr[left_child] > arr[right_child]:
                    smaller = 2*i+2
            
            if arr[smaller] < arr[i]:
                temp = arr[i]
                arr[i] = arr[smaller]
                arr[smaller] = temp
                i = smaller
            else:
                break
    
    return arr
def pop_from_heap(arr):
    arr[0], arr[-1] = arr[-1], arr[0]
    k = arr.pop()
    i = 0

    while i < len(arr)//2:
        left_child = 2*i+1
        right_child = 2*i+2
        
        smaller = 2*i+1
        if 2*i + 2 < len(arr):
            if arr[left_child] > arr[right_child]:
                smaller = 2*i+2
        
        if arr[smaller] < arr[i]:
            temp = arr[i]
            arr[i] = arr[smaller]
            arr[smaller] = temp
            i = smaller
        else:
            break

    return k

def heap_sort(arr):
    arr = heapify(arr)
    res = []
    for i in range(len(arr)):
        res.append(pop_from_heap(arr))
    return res

def run_sort_tests():
    # Danh sách các test case từ cơ bản đến trường hợp biên (edge cases)
    test_cases = [
        ("Mảng rỗng", []),
        ("Mảng 1 phần tử", [42]),
        ("Mảng thông thường", [6, 9, 3, 1, 5]),
        ("Mảng đã sắp xếp sẵn", [1, 2, 3, 4, 5]),
        ("Mảng sắp xếp ngược", [5, 4, 3, 2, 1]),
        ("Mảng có phần tử trùng lặp", [4, 2, 4, 1, 2, 1]),
        ("Mảng toàn phần tử giống nhau", [7, 7, 7, 7]),
        ("Mảng có số âm và số 0", [-3, 0, -1, 5, 2, -10]),
        ("Mảng số thực", [3.14, 1.5, -2.5, 0.0, 1.5])
    ]

    print("Bắt đầu chạy test...")
    for name, data in test_cases:
        # Tạo bản sao để tránh việc hàm sort làm thay đổi (mutate) dữ liệu gốc
        input_data = data.copy()
        expected = sorted(data)
        actual = heap_sort(input_data)

        # Kiểm tra kết quả, nếu sai sẽ báo lỗi kèm chi tiết
        assert actual == expected, (
            f"\n❌ LỖI ở case [{name}]:"
            f"\n   - Input:    {data}"
            f"\n   - Expected: {expected}"
            f"\n   - ACtual:  {actual}"
        )
        print(f"✅ Pass: {name}")

    print("\n🎉 Tất cả các test case đều vượt qua!")

if __name__ == "__main__":
    run_sort_tests()
