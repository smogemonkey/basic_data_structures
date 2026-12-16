class Heap:
    def __init__(self):
        self.heap = []

    def insert(self, num):
        self.heap.append(num)
        i = len(self.heap) - 1
        while i > 0:
            print(i)
            parent_i = (i-1)//2
    
            if self.heap[parent_i] <= self.heap[i]:
                break
            else:
                temp = self.heap[i]
                self.heap[i] = self.heap[parent_i]
                self.heap[parent_i] = temp
                i = parent_i


    def pop(self):
        temp = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap[-1] = temp

        res = self.heap.pop()

        i = 0

        while i < len(self.heap)//2:
            left_child = 2*i+1
            right_child = 2*i+2
            
            smaller = 2*i+1
            if 2*i + 2 < len(self.heap):
                if self.heap[left_child] > self.heap[right_child]:
                    smaller = 2*i+2
            
            if self.heap[smaller] < self.heap[i]:
                temp = self.heap[i]
                self.heap[i] = self.heap[smaller]
                self.heap[smaller] = temp
                i = smaller
            else:
                break

        return res


if __name__ == "__main__":
    heap1 = Heap()

    # 1. Test insert các số lộn xộn (cả số âm và số trùng)
    nums = [15, 3, 17, 10, -2, 10, 84, 6,13,24,35,46,57,1,39,26]
    # nums = [15, 3, -2, 10, 84]
    for x in nums:
        heap1.insert(x)
        # print("Inserted " + str(x) + ": ")
        # for i in range(len(heap1.heap)):
        #     print(heap1.heap[i], end = " ")
        # print("\n")

    # for i in range(len(heap1.heap)):
    #     print(heap1.heap[i], end = " ")
    # 2. Test pop toàn bộ phần tử ra
    result = []
    for _ in range(len(nums)):
        result.append(heap1.pop())

    print("Kết quả pop ra:", result)

    # 3. Kiểm tra tự động (Nếu là Max-Heap thì sửa thành sorted(nums, reverse=True))
    assert result == sorted(nums), f"Lỗi! Mong đợi {sorted(nums)} nhưng nhận được {result}"
    print("Test PASS 100%!")
    heap2 = Heap()
    heap2.insert(10)
    heap2.insert(4)
    assert heap2.pop() == 4, "Test 2 lỗi ở lần pop 1"   # Còn lại: [10]
    
    heap2.insert(15)
    heap2.insert(2)
    heap2.insert(8)
    assert heap2.pop() == 2, "Test 2 lỗi ở lần pop 2"   # Còn lại: [8, 10, 15]
    assert heap2.pop() == 8, "Test 2 lỗi ở lần pop 3"   # Còn lại: [10, 15]
    print("Test 2 (Insert & Pop đan xen): PASS!")