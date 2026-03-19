class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# 🔥 الإضافة
def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.data:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


# 🔍 البحث
def search(root, value):

        if  root is None:

            return False

        if root.data == value:

            return True

        if value< root.data:

            return search(root.left ,value)

        else:

            return search(root.right , value)


# 📌 الطباعة (ترتيب)
def inorder(node):
    if node:
        inorder(node.left)
        print(node.data)
        inorder(node.right)


# =========================
# 🎯 البرنامج الرئيسي
# =========================

root = None

# قيم للشجرة
values = [10, 5, 15, 3, 7, 12, 20]

# نبني الشجرة
for v in values:
    root = insert(root, v)

# نطبع الشجرة
print("الشجرة مرتبة:")
inorder(root)


# نجرب البحث
print("\nبحث:")

print("هل 50 موجود؟", search(root, 50))   # True
print("هل 100 موجود؟", search(root, 100)) # False