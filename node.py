class Node:
    def __init__(self, freq, smallest, byte=None, left=None, right=None):
        self.freq = freq
        self.smallest = smallest
        self.byte = byte
        self.left = left
        self.right = right

    def is_leaf(self):
        return self.left is None and self.right is None