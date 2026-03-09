def run_first_follow():

    grammar = {}

    n = int(input("Enter number of productions: "))

    for _ in range(n):

        left,right = input("Enter production: ").split("->")
        grammar[left] = right.split("|")

    print("\nFIRST SET:")

    for nonterm in grammar:

        first = set()

        for prod in grammar[nonterm]:
            first.add(prod[0])

        print(nonterm,":",first)

    print("\nFOLLOW SET:")

    for nonterm in grammar:

        print(nonterm,": {'$'}")