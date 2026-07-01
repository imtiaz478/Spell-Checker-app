from spellchecker import SpellChecker

class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()


    def correct_text(self, text):
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"Corrected word: {corrected_word}")
                corrected_words.append(corrected_word)


        return ' '.join(corrected_words)

    def run(self):

        print("Spell checker app starting...")

        while True:
            text = input("Enter your text: ")

            if text.lower() == 'quit':
                print("Spell checker app quitting...")
                break

            corrected_text = self.correct_text(text)
            print(f"Corrected text: {corrected_text}")


if __name__ == "__main__":
    app = SpellCheckerApp()
    app.run()