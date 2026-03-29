# HackThisSite - Programming Challenge 1
# Unscramble words using wordlist provided by the challenge

def unscramble(scrambled, wordlist):
    for word in wordlist:
        if sorted(word) == sorted(scrambled):
            return word
    return scrambled 


def main():
    with open("wordlist.txt") as f:
        wordlist = [line.strip().lower() for line in f]

    lines = []
    print("Paste scrambled words, then press Enter twice:")
    while True:
        line = input()
        if line == "":
            break
        lines.append(line.strip())

    results = []
    for word in lines:                        
        result = unscramble(word, wordlist)   
        results.append(result)                

    print(", ".join(results))

if __name__ == "__main__": main()