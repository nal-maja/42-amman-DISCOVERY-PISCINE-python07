
import sys

if len(sys.argv) == 2:
    word = sys.argv[1]
    result = ""

    for letter in word:
        if letter == "z":
            result += "z"

    if result:
        print(result)
    else:
        print("none")
else:
    print("none")
