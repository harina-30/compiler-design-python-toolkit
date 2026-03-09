def run_parsing_table():

    rows = int(input("Enter number of non-terminals: "))
    cols = int(input("Enter number of terminals: "))

    table = []

    for i in range(rows):

        row = []

        for j in range(cols):

            value = input(f"Enter entry [{i}][{j}]: ")
            row.append(value)

        table.append(row)

    with open("output/parsing_table.txt","w") as f:

        for row in table:

            line = "\t".join(row)

            print(line)
            f.write(line+"\n")

    print("Saved to output/parsing_table.txt")