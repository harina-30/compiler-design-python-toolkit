def run_left_recursion():

    production = input("Enter production (E->E+T|T): ")

    left,right = production.split("->")

    alpha,beta = right.split("|")

    alpha = alpha[1:]

    print("\nAfter removing left recursion:")

    print(f"{left} -> {beta}{left}'")

    print(f"{left}' -> {alpha}{left}' | ε")