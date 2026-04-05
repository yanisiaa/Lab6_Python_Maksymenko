from urllib.parse import unquote
import pyperclip

url = input("Введіть закодоване посилання: ")

decoded = unquote(url)

print("\nРозкодоване посилання:")
print(decoded)

pyperclip.copy(decoded)
print("\nСкопійовано в буфер обміну")