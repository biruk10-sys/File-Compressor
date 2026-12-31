Huffman File Compressor
Data Structures and Algorithms mini-project

This program compresses one file using a Huffman tree and can restore it again.
It needs Python 3. No extra libraries are needed, and there is no build step.

How to run

    python huff.py compress notes.txt notes.huf
    python huff.py decompress notes.huf restored.txt

If "python" does not work on your computer, try "python3".

How to run the tests

    python tests.py

This creates the test files inside a folder called test_files and prints PASS or FAIL.

Files

huff.py - the main file, reads the command
node.py - the tree node
tree.py - counts bytes, builds the tree and makes the codes
compress.py - compression
decompress.py - decompression and error checks
tests.py - the tests
