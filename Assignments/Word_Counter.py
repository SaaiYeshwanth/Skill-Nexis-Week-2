file = input("Enter the file name with '.txt' extension: ")
if not file.endswith(".txt"):
    file += ".txt"

try:
    with open(file, "r") as f:
        words = 0
        lines = 0
        char = 0

        for line in f:
            lines += 1
            words += len(line.split())
            char += len(line)

        print(f"No. of Words = {words}")
        print(f"No. of Lines = {lines}")
        print(f"No. of Characters (including special escaping characters) = {char}")

except FileNotFoundError:
    print("File doesn't exist")