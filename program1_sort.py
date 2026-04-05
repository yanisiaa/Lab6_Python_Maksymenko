import re

ukr = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
lat = "abcdefghijklmnopqrstuvwxyz"


def sort_key(word):
    w = word.lower()

    for ch in w:
        if ch in ukr:
            return (0, ukr.index(ch), w)
        if ch in lat:
            return (1, lat.index(ch), w)

    return (2, 999, w)


file = open("input_text.txt", "r", encoding="utf-8")
text = file.read()
file.close()

print("Початковий текст:\n")
print(text)

words = re.findall(r"[A-Za-zА-Яа-яІіЇїЄєҐґ_'-]+", text)

print("\nСписок слів:")
print(words)

sorted_words = sorted(words, key=sort_key)

print("\nВідсортований список:")
print(sorted_words)