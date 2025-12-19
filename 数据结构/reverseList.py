class ListNode():
    def __init__(self, x):
        self.val = x
        self.next = None


# node1 = ListNode(1)
# node1.next = None
#
# node2 = ListNode(2)
# node2.next = node1
#
# node3 = ListNode(3)
# node3.next = node2

# print(node3.val)
# print(node3.next.val)
# print(node2.val)
# print(node2.next.val)
# print(node1.val)

for i in range(1,6):
    node = ListNode(i)
    if i == 5:
        node.next = None
        continue
    node.next = node


