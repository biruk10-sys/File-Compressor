from node import Node


# count how many times each byte appears
def count_bytes(data):
    freq = {}
    for b in data:
        if b in freq:
            freq[b] = freq[b] + 1
        else:
            freq[b] = 1
    return freq


# used for sorting: first by frequency, then by smallest byte
def get_key(node):
    return (node.freq, node.smallest)


def build_tree(freq):
    nodes = []
    for b in freq:
        nodes.append(Node(freq[b], b, byte=b))

    if len(nodes) == 0:
        return None

    # join the two lowest nodes until only the root is left
    while len(nodes) > 1:
        nodes.sort(key=get_key)
        first = nodes.pop(0)
        second = nodes.pop(0)

        total = first.freq + second.freq
        smallest = min(first.smallest, second.smallest)
        parent = Node(total, smallest, left=first, right=second)
        nodes.append(parent)

    return nodes[0]


# go down the tree, left is 0 and right is 1
def make_codes(node, code, codes):
    if node.is_leaf():
        codes[node.byte] = code
        return

    make_codes(node.left, code + "0", codes)
    make_codes(node.right, code + "1", codes)
