class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        if not self.head:
            self.head = ListNode(val)
            return
        tmp = self.head
        while tmp.next != None:
            tmp = tmp.next
        tmp.next = ListNode(val)
    
    def prepend(self, val):
        newhead = ListNode(val)
        newhead.next = self.head
        self.head = newhead
        return
    
    def delete(self, val):
        if self.head.val == val:
            self.head = self.head.next
            return
        
        tmp = self.head
        while tmp.next.val != val:
            tmp = tmp.next
        temp_next = tmp.next
        tmp.next = tmp.next.next
        temp_next.next = None
        return


        

if __name__ == "__main__":
    # 1. Test thêm cuối / thêm đầu / giá trị trùng & âm
    ll1 = LinkedList()
    vals = [10, -3, 25, 10, 0]
    for x in vals:
        ll1.append(x)
    ll1.prepend(99)

    out1 = []
    curr = ll1.head
    while curr:
        out1.append(curr.val)
        curr = curr.next
    expected1 = [99, 10, -3, 25, 10, 0]
    assert out1 == expected1, f"Test 1 lỗi: Mong đợi {expected1}, nhận được {out1}"
    print("Test 1 (Append & Prepend): PASS!")

    # 2. Test xóa đan xen (đầu, giữa, cuối, phần tử trùng)
    ll2 = LinkedList()
    for x in [1, 2, 3, 2, 4]:
        ll2.append(x)

    ll2.delete(1)   # xóa đầu -> [2, 3, 2, 4]
    ll2.delete(3)   # xóa giữa -> [2, 2, 4]
    ll2.delete(4)   # xóa cuối -> [2, 2]

    out2 = []
    curr = ll2.head
    while curr:
        out2.append(curr.val)
        curr = curr.next
    expected2 = [2, 2]
    assert out2 == expected2, f"Test 2 lỗi: Mong đợi {expected2}, nhận được {out2}"
    print("Test 2 (Xóa đầu/giữa/cuối): PASS!")

    # 3. Test danh sách 1 phần tử & xóa hết về rỗng
    ll3 = LinkedList()
    ll3.append(7)
    ll3.delete(7)
    assert ll3.head is None, "Test 3 lỗi: Danh sách phải rỗng sau khi xóa hết"
    print("Test 3 (Xóa về rỗng): PASS!")