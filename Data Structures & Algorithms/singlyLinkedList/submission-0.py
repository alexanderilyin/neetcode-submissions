from typing import List, Optional


class Node:
    def __init__(self, val: int):
        self.val = val
        self.next: Optional["Node"] = None


class LinkedList:

    def __init__(self):
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None

    def get(self, index: int) -> int:
        cur = self.head

        while cur and index > 0:
            cur = cur.next
            index -= 1

        return cur.val if cur else -1

    def insertHead(self, val: int) -> None:
        node = Node(val)

        if not self.head:
            self.head = self.tail = node
            return

        node.next = self.head
        self.head = node

    def insertTail(self, val: int) -> None:
        node = Node(val)

        if not self.tail:
            self.head = self.tail = node
            return

        self.tail.next = node
        self.tail = node

    def remove(self, index: int) -> bool:
        if not self.head:
            return False

        if index == 0:
            self.head = self.head.next

            if not self.head:
                self.tail = None

            return True

        prev = self.head
        cur = self.head.next

        while cur and index > 1:
            prev = cur
            cur = cur.next
            index -= 1

        if not cur:
            return False

        prev.next = cur.next

        if cur == self.tail:
            self.tail = prev

        return True

    def getValues(self) -> List[int]:
        result = []
        cur = self.head

        while cur:
            result.append(cur.val)
            cur = cur.next

        return result