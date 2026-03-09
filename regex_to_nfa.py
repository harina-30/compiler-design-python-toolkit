class State:

    def __init__(self):
        self.transitions = {}

class NFA:

    def __init__(self):
        self.states = []

def run_regex_to_nfa():

    with open("input/regex.txt") as f:
        regex = f.read().strip()

    print("Regex:", regex)

    states = []

    for i in range(len(regex)+1):
        states.append(State())

    for i,char in enumerate(regex):

        states[i].transitions[char] = i+1

    print("\nNFA Transitions:")

    for i,state in enumerate(states):

        for symbol,to in state.transitions.items():

            print(f"q{i} --{symbol}--> q{to}")