from tree import build_tree


def read_line(archive, pos):
    end = archive.find(b"\n", pos)

    if end == -1:
        raise ValueError("header is not complete")

    return archive[pos:end], end + 1


def read_number(text):
    if not text.isdigit():
        raise ValueError("bad or missing number in header")

    if len(text) > 1 and text.startswith(b"0"):
        raise ValueError("number has a leading zero")

    return int(text)
def read_header(archive):
    if not archive.startswith(b"HUF1\n"):
        raise ValueError("invalid signature, this is not a HUF1 file")

    line, pos = read_line(archive, 5)
    k = read_number(line)

    if k > 256:
        raise ValueError("too many distinct bytes")

    freq = {}
    last_byte = -1

    for i in range(k):
        line, pos = read_line(archive, pos)
        parts = line.split(b" ")

        if len(parts) != 2:
            raise ValueError("missing table entry")

        byte = read_number(parts[0])
        count = read_number(parts[1])

        if byte > 255 or byte <= last_byte or count == 0:
            raise ValueError("bad table entry")

        freq[byte] = count
        last_byte = byte

    return freq, archive[pos:]
def decode(payload, root, total):
    result = bytearray()
    node = root
    used = 0

    for byte in payload:
        if len(result) == total:
            break

        used += 1

        for i in range(7, -1, -1):
            bit = (byte >> i) & 1

            if bit == 0:
                node = node.left
            else:
                node = node.right

            if node.is_leaf():
                result.append(node.byte)
                node = root

                if len(result) == total:
                    break

    if len(result) < total:
        raise ValueError("payload ended too early")

    if used < len(payload):
        raise ValueError("extra data after the payload")

    return bytes(result)
def decompress(input_name, output_name):
    with open(input_name, "rb") as f:
        archive = f.read()

    freq, payload = read_header(archive)

    if len(freq) <= 1:
        if len(payload) > 0:
            raise ValueError("this file should not have a payload")

        data = b""

        for b in freq:
            data = bytes([b]) * freq[b]

    else:
        root = build_tree(freq)
        data = decode(payload, root, sum(freq.values()))

    # we only write after everything was decoded correctly
    with open(output_name, "wb") as f:
        f.write(data)

    print("File restored:", output_name)