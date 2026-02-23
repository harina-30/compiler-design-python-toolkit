from modules.lexical_analyzer import run_lexical_analyzer
from modules.regex_to_nfa import run_regex_to_nfa
from modules.nfa_to_dfa import run_nfa_to_dfa
from modules.first_follow import run_first_follow
from modules.left_recursion import run_left_recursion
from modules.parsing_table import run_parsing_table

def main():

    while True:

        print("\nCOMPILER DESIGN TOOLKIT\n")
        print("1. Lexical Analyzer")
        print("2. Regex → NFA")
        print("3. NFA → DFA")
        print("4. FIRST and FOLLOW")
        print("5. Remove Left Recursion")
        print("6. Parsing Table")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            run_lexical_analyzer()

        elif choice == "2":
            run_regex_to_nfa()

        elif choice == "3":
            run_nfa_to_dfa()

        elif choice == "4":
            run_first_follow()

        elif choice == "5":
            run_left_recursion()

        elif choice == "6":
            run_parsing_table()

        elif choice == "7":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()