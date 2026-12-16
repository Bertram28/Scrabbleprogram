import os
import pickle
import re

import wx

import gui

FOLDER = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(FOLDER, "ordbog.csv")
PICKLE_PATH = os.path.join(FOLDER, "ordbog.pkl")


def read_words(encoding):
    words = set()
    with open(CSV_PATH, encoding=encoding) as file:
        for line in file:
            for field in re.split(r"[;,\t]", line):
                word = field.strip().strip('"').strip().casefold()
                if word:
                    words.add(word)
    return words


def load_words():
    newest = max(os.path.getmtime(CSV_PATH), os.path.getmtime(__file__))
    if os.path.exists(PICKLE_PATH) and os.path.getmtime(PICKLE_PATH) >= newest:
        with open(PICKLE_PATH, "rb") as file:
            return pickle.load(file)

    try:
        words = read_words("utf-8-sig")
    except UnicodeDecodeError:
        words = read_words("cp1252")

    print(f"Indlæste {len(words)} ord, fx: {list(words)[:10]}")

    with open(PICKLE_PATH, "wb") as file:
        pickle.dump(words, file)
    return words


class WordChecker(gui.MainFrame):
    def __init__(self):
        super().__init__(None)
        self.words = load_words()
        self.point = [0, 0]  # spiller 1 og spiller 2
        self.tur = 0         # 0 = spiller 1, 1 = spiller 2
        self.vis_point()

    def vis_point(self):
        self.spiller1point.SetLabel(str(self.point[0]))
        self.spiller2point.SetLabel(str(self.point[1]))
        self.Layout()

    def on_check(self, event):
        word = self.txt_word.GetValue().strip()

        if not word:
            message = f"Spiller {self.tur + 1}: skriv et ord"
        elif word.casefold() in self.words:
            antal = sum(tegn.isalpha() for tegn in word)
            self.point[self.tur] += antal
            message = f'"{word}" giver {antal} point til spiller {self.tur + 1}'
            self.tur = 1 - self.tur  # skift spiller
            message += f". Nu er det spiller {self.tur + 1}"
            self.txt_word.Clear()
        else:
            message = f'"{word}" er ikke et ord. Spiller {self.tur + 1} prøver igen'

        self.lbl_result.SetLabel(message)
        self.vis_point()

    def afslut(self, event):
        self.Close()


if __name__ == "__main__":
    app = wx.App()
    WordChecker().Show()
    app.MainLoop()
