def run_nfa_to_dfa():

    n = int(input("Enter number of states: "))
    symbols = input("Enter symbols: ").split()

    nfa = {}

    for i in range(n):

        nfa[i] = {}

        for symbol in symbols:

            to = input(f"Transition from {i} using {symbol}: ")
            nfa[i][symbol] = to

    dfa = nfa.copy()

    with open("output/dfa.txt","w") as f:

        for state in dfa:

            for symbol in dfa[state]:

                line = f"DFA[{state}][{symbol}] = {dfa[state][symbol]}"
                print(line)
                f.write(line+"\n")

    print("Saved to output/dfa.txt")