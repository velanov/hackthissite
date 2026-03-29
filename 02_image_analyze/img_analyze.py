# HackThisSite - Programming Challenge 2

from PIL import Image


MORSE = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D',
    '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H',
    '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L',
    '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P',
    '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X',
    '-.--': 'Y', '--..': 'Z',
    '-----': '0', '.----': '1', '..---': '2', '...--': '3',
    '....-': '4', '.....': '5', '-....': '6', '--...': '7',
    '---..': '8', '----.': '9'
}

def main():
    im = Image.open("image.png").convert("RGB")
    
    i = 0
    width, height = im.size
    white_positions = [] 
    for y in range(height):
        for x in range(width):
            pixel = im.getpixel((x,y))
            if pixel == (255,255,255):
                white_positions.append(i) 
            i += 1 

    text = ""
    prev = 0
    for pos in white_positions:
        text += chr(pos - prev)
        prev = pos


    print(text)
    print("White pixels found:", len(white_positions))

    words = []
    current_word = ""

    for symbol in text.split():
        if symbol == "/":
            words.append(current_word)
            current_word = ""
        else:
            current_word += MORSE[symbol]

    words.append(current_word)
    print(" ".join(words))


if __name__ == "__main__": main()