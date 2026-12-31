Huffman File Compressor
Data Structures and Algorithms mini-project

This program compresses one file using a Huffman tree and can restore it again byte
for byte.Bytes that appear many times get short codes and bytes that appear only a
few times get long codes, so most files with a lot of repetition become smaller.

What you need

Python 3. No extra libraries are needed, and there is no build step.

How to run

Open a terminal in the project folder.

To compress a file:

    python huff.py compress notes.txt notes.huf

To get the file back:

    python huff.py decompress notes.huf restored.txt

If "python" does not work on your computer, try "python3".

notes.txt is only an example name. You can use any file, but it has to exist.
The output file is replaced if it already exists. The input and output can not be
the same file.


What it prints

After compressing, the program shows the original size, the archive size and the
percentage saved. For example, for a file that contains only BANANA:

    Original size: 6 bytes
    Archive size: 24 bytes
    Percentage saved: -300.0 %

A negative number means the archive is bigger than the original. This happens with
very small files because the header also takes space. For an empty file it prints N/A.


The .huf file

The file starts with a text header:

    HUF1
    number of different bytes
    one line for each byte: the byte value and how many times it appears

After the header comes the compressed data. If the last byte is not full, it is
filled with zeros. There is no compressed data if the input is empty or has only
one kind of byte.


Errors

The program shows an error message if:

    the input file can not be opened
    the file does not start with HUF1
    the header or the table is broken
    the compressed data ends too early or has extra bytes

When decompression fails, no restored file is written.


How to run the tests

    python tests.py

This creates the test files inside a folder called test_files and prints PASS or FAIL
for each check. It tests an empty file, one repeated byte, BANANA, ABCD, all 256 byte
values, BANANA 1000 times and three damaged archives.


Files

huff.py - the main file, reads the command
node.py - the tree node
tree.py - counts bytes, builds the tree and makes the codes
compress.py - writes the header and the compressed data
decompress.py - reads the header, decodes the data and checks for errors
tests.py - makes the test files and runs the tests
