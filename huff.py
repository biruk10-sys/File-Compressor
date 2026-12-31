import os
import sys

from compress import compress
from decompress import decompress


def main():
    
    if len(sys.argv) != 4:
      print("Usage:")
      print("  python huff.py compress <input> <output>")
      print("  python huff.py decompress <input> <output>")
      sys.exit(1)

    command = sys.argv[1]
    input_name = sys.argv[2]
    output_name = sys.argv[3]
    # so we don't overwrite the input file
    same = (
        os.path.exists(output_name)
        and os.path.exists(input_name)
        and os.path.samefile(input_name, output_name)
    )

    if same:
        print("Error: input and output must be different files")
        sys.exit(1)

    
    try:
        if command == "compress":
            compress(input_name, output_name)
        elif command == "decompress":
            decompress(input_name, output_name)
        else:
            print("Error: unknown command", command)
            sys.exit(1)

    except OSError as e:
        print("Error: could not open file:", e)
        sys.exit(1)

    except ValueError as e:
        print("Error:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()    