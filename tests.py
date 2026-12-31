import os
import subprocess
import sys


def write_file(name, data):
    with open(name, "wb") as f:
        f.write(data)


def read_file(name):
    with open(name, "rb") as f:
        return f.read()


def run(command, input_name, output_name):
    return subprocess.run([sys.executable, "huff.py", command, input_name, output_name],
                          capture_output=True, text=True)


def check(condition, message):
    if condition:
        print("  PASS:", message)
    else:
        print("  FAIL:", message)


def test_file(name, data):
    print(name)
    path = "test_files/" + name
    write_file(path + ".txt", data)

    result = run("compress", path + ".txt", path + ".huf")
    print(result.stdout, end="")
    run("decompress", path + ".huf", path + ".out")

    check(read_file(path + ".out") == data, "restored file is the same")
    return read_file(path + ".huf")


os.makedirs("test_files", exist_ok=True)

archive = test_file("empty", b"")
check(len(archive) == 7, "archive is 7 bytes")

archive = test_file("repeated", b"A" * 1000)
check(archive == b"HUF1\n1\n65 1000\n", "no payload")

archive = test_file("banana", b"BANANA")
check(archive == b"HUF1\n3\n65 3\n66 1\n78 2\n\x9b\x00", "header and payload match")

archive = test_file("abcd", b"ABCD")
check(archive.endswith(b"68 1\n\x1b"), "payload is 1B")

test_file("binary", bytes(range(256)))

archive = test_file("banana1000", b"BANANA" * 1000)
check(len(archive) < 6000, "archive is below 6000 bytes")

good = read_file("test_files/banana.huf")
damaged = {
    "bad_signature": b"XXXX" + good[4:],
    "missing_line": good.replace(b"66 1\n", b""),
    "short_payload": good[:-1],
}

for name in damaged:
    print(name)
    path = "test_files/" + name
    write_file(path + ".huf", damaged[name])
    if os.path.exists(path + ".out"):
        os.remove(path + ".out")

    result = run("decompress", path + ".huf", path + ".out")
    print(result.stdout, end="")
    check(result.returncode != 0, "got an error")
    check(not os.path.exists(path + ".out"), "no output file was made")