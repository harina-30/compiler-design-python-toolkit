import re

keywords = {
    "int","float","if","else","while",
    "return","for","do","break","continue"
}

def run_lexical_analyzer():

    with open("input/source_code.txt","r") as f:
        code = f.read()

    tokens = []

    words = re.findall(r'\w+|[^\s\w]', code)

    for word in words:

        if word in keywords:
            tokens.append(("KEYWORD",word))

        elif word.isdigit():
            tokens.append(("NUMBER",word))

        elif re.match(r'[a-zA-Z_]\w*',word):
            tokens.append(("IDENTIFIER",word))

        elif word in "+-*/=<>(){};":
            tokens.append(("OPERATOR",word))

        else:
            tokens.append(("UNKNOWN",word))

    with open("output/tokens.txt","w") as f:

        for token in tokens:

            print(token)
            f.write(str(token)+"\n")

    print("Tokens saved in output/tokens.txt")