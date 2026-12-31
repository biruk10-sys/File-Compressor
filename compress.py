from tree import count_bytes, build_tree, make_codes

def make_header(freq):
    header = "HUF1\n"
    header += str(len(freq)) + "\n"
    for b in sorted(freq):
        header += str(b) + " " + str(freq[b]) + "\n"
    return header.encode("ascii")
def make_payload(data, codes):
    payload = bytearray()
    bits = ""

    for b in data:
        bits += codes[b]

        while len(bits) >= 8:
            payload.append(int(bits[:8], 2))
            bits = bits[8:]

    if len(bits) > 0:
        while len(bits) < 8:
            bits += "0"

        payload.append(int(bits, 2))

    return bytes(payload)
def compress(input_name, output_name):
    with open(input_name, "rb") as f:
        data = f.read()

    freq = count_bytes(data)
    archive = make_header(freq)
    if len(freq) > 1:
        root = build_tree(freq)
        codes = {}

        make_codes(root, "", codes)

        archive += make_payload(data, codes)
    with open(output_name, "wb") as f:
        f.write(archive)

    print("Original size:", len(data), "bytes")
    print("Archive size:", len(archive), "bytes")

    if len(data) == 0:
        print("Percentage saved: N/A")
    else:
        saved = 100 * (1 - len(archive) / len(data))
        print("Percentage saved:", round(saved, 2), "%")
        