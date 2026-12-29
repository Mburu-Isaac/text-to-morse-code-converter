from dataclasses import dataclass, field

MORSE_CODE_MAP = {
    # alphabet
    "A":".-",
    "B":"-...",
    "C":"-.-.",
    "D":"-..",
    "E":".",
    "F":"..-.",
    "G":"--.",
    "H":"....",
    "I":"..",
    "J":".---",
    "k":"-.-",
    "L":".-..",
    "M":"--",
    "N":"-.",
    "O":"---",
    "P":".--.",
    "Q":"--.-",
    "R":".-.",
    "S":"...",
    "T":"-",
    "U":"..-",
    "V":"...-",
    "W":".--",
    "X":"-..-",
    "Y":"-.--",
    "Z":"--..",
    # numerics
    "0":"-----",
    "1":".----",
    "2":"..---",
    "3":"...--",
    "4":"....-",
    "5":".....",
    "6":"-....",
    "7":"--...",
    "8":"---..",
    "9":"----.",
    #punctuations
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "'": ".----.",
    "!": "-.-.--",
    "/": "-..-.",
    "&": ".-...",
    ":": "---...",
    ";": "-.-.-.",
    "=": "-...-",
    "+": ".-.-.",
    "-": "-....-",
    "_": "..--.-",
    '"': ".-..-.",
    "$": "...-..-",
    "@": ".--.-.",
    "(":"-.--.",
    ")":"-.--.-"
}

@dataclass(frozen=True)
class Morse:

    map_morse: dict["str", "str"] = field(
        default_factory=lambda: MORSE_CODE_MAP.copy()
    )

    def lookup_character(self, character):
        return self.map_morse.get(character.upper())

class MorseCodeTranslator:

    def __init__(
            self,
            morse=Morse(),
            unknown_character="?",
            character_separator=" ",
            word_separator="/",
        ):
            self.morse = morse 
            self.unknown_character = unknown_character
            self.character_separator = character_separator
            self.word_separator = word_separator


    def translate_word(self, word: str) -> str:

        translated_characters = []

        for character in word:
            morse_character_equivalent = self.morse.lookup_character(character=character)

            if morse_character_equivalent is not None:
                translated_characters.append(morse_character_equivalent)
            else:
                translated_characters.append(self.unknown_character)

        return self.character_separator.join(translated_characters)
        

translator = MorseCodeTranslator()
translated_word = translator.translate_word("mburu")

print(translated_word)