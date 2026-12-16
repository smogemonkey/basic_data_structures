class TreeNode:
    def __init__(self, val = None):
        self.val = val
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
    
    def insert(self, val):
        newNode = TreeNode(val)
        if not self.root:
            self.root = newNode 
            return
        tmp = self.root
        assigned = False
        while not assigned:
            if tmp.val > val:
                if not tmp.left:
                    tmp.left = newNode
                    assigned = True
                tmp = tmp.left
            else:
                if not tmp.right:
                    tmp.right = newNode
                    assigned = True
                tmp = tmp.right
        return
    
    # replace the node with the largest element that is smaller than current
    # (can also be done with finding lowest element that is larger than current)
    def delete(self, val):
        # 0 con
        if not self.root: return

        if self.root.val == val and not self.root.left and not self.root.right: 
            self.root = None
            return
        # search
        to_delete = self.root
        parent = None
        while to_delete.val != val:
            parent = to_delete
            if val < to_delete.val:
                to_delete = to_delete.left
            else:
                to_delete = to_delete.right 
        # if to_delete does not have left child
        if not to_delete.left:
            if not parent:
                self.root = to_delete.right
            elif to_delete == parent.left:
                parent.left = to_delete.right
            elif to_delete == parent.right:
                parent.right = to_delete.right
            return
        

        #to_delete has left child
        tmp = to_delete
        parent = to_delete
        to_delete = to_delete.left

        while to_delete.right:
            parent = to_delete
            to_delete = to_delete.right
        to_delete.val, tmp.val = tmp.val, to_delete.val

        if to_delete == parent.left:
            parent.left = to_delete.left
        else:
            parent.right = to_delete.left
        return

        # 2 con

    def prt_r(self):
        print("root is:", self.root.val)
        if self.root.left:
            print(self.root.left.val)
        if self.root.right:
            print(self.root.right.val)

    def prt(self):
        def _prt(node):
            if node:
                print(node.val, end = " ")
                _prt(node.left)
                _prt(node.right)
        _prt(self.root)
        return

    def search(self, val):
        def _search(root):
            if root and root.val == val:
                return True
            if not root:
                return False
            return _search(root.left) or _search(root.right)         
        return _search(self.root)
    def inorder(self):
        result = []
        def _inorder(root):
            if not root:
                return
            _inorder(root.left)
            result.append(root.val)
            _inorder(root.right)
        
        _inorder(self.root)
        return result

# test
if __name__ == "__main__":
    # --- TEST CASE 1: Insert và duyệt cây Inorder (Kiểm tra thứ tự tăng dần của BST) ---
    tree = BinaryTree()
    nums = [10, 5, 15, 2, 7, 12, 20]
    for x in nums:
        tree.insert(x)
    print(tree.inorder())
    # Duyệt Inorder trên BST luôn phải trả về mảng đã sắp xếp tăng dần
    assert tree.inorder() == sorted(nums), f"Test 1 lỗi: {tree.inorder()}"
    print("Test 1 (Insert & Inorder): PASS!")

    # --- TEST CASE 2: Tìm kiếm phần tử (Search) ---
    assert tree.search(7) is True, "Test 2 lỗi: Không tìm thấy 7 (đang có trong cây)"
    assert tree.search(10) is True, "Test 2 lỗi: Không tìm thấy node gốc 10"
    assert tree.search(99) is False, "Test 2 lỗi: Tìm thấy 99 (không có trong cây)"
    print("Test 2 (Search): PASS!")

        # --- TEST CASE 3: Xóa node lá (Leaf node - 0 con) ---
    # Cây hiện tại: [2, 5, 7, 10, 12, 15, 20]
    tree.delete(2)
    assert tree.search(2) is False, "Test 3 lỗi: Node 2 đáng lẽ phải bị xóa"
    assert tree.inorder() == sorted([5, 7, 10, 12, 15, 20]), f"Test 3 lỗi cấu trúc cây: {tree.inorder()}"
    print("Test 3 (Xóa node lá): PASS!")

    # --- TEST CASE 4: Xóa node có 1 con (One child) ---
    # Sau khi xóa 2, node 5 chỉ còn duy nhất con phải là 7
    tree.delete(5)
    assert tree.search(5) is False, "Test 4 lỗi: Node 5 đáng lẽ phải bị xóa"
    assert tree.search(7) is True, "Test 4 lỗi: Con của 5 là 7 bị mất theo"
    assert tree.inorder() == sorted([7, 10, 12, 15, 20]), f"Test 4 lỗi cấu trúc cây: {tree.inorder()}"
    print("Test 4 (Xóa node có 1 con): PASS!")

    # --- TEST CASE 5: Xóa node có 2 con & Xóa node gốc (Two children & Root) ---
    # Node 15 có 2 con (12 và 20)
    tree.prt()
    tree.delete(15)
    tree.prt()
    assert tree.search(15) is False, "Test 5 lỗi: Node 15 đáng lẽ phải bị xóa"
    assert tree.inorder() == sorted([7, 10, 12, 20]), f"Test 5 lỗi sau khi xóa 15: {tree.inorder()}"

    # Node gốc 10 cũng có 2 con (nhánh trái 7, nhánh phải 12-20)
    tree.delete(10)
    assert tree.search(10) is False, "Test 5 lỗi: Node gốc 10 đáng lẽ phải bị xóa"
    assert tree.inorder() == sorted([7, 12, 20]), f"Test 5 lỗi sau khi xóa gốc 10: {tree.inorder()}"
    print("Test 5 (Xóa node có 2 con & Xóa gốc): PASS!")

    tree.prt_r()
    tree.delete(7)
    tree.prt_r()
    tree.delete(12)
    tree.delete(20)
    assert tree.inorder() == [], f"Test 6 lỗi: Cây phải rỗng sau khi xóa hết, nhận được {tree.inorder()}"
    print("Test 6 (Xóa node không tồn tại & Xóa cạn cây): PASS!")