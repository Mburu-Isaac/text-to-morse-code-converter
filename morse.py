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
            morse: Morse | None = None,
            unsupported_character="?",
            character_separator=" ",
            word_separator="/",
        ):
            self.morse = morse
            self.unsupported_character = unsupported_character
            self.character_separator = character_separator
            self.word_separator = word_separator

morse = Morse()
print(morse.lookup_character("i"))

translator = MorseCodeTranslator()
print(translator.morse)
