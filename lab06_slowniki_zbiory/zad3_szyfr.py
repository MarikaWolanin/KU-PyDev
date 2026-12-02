# Lab 06 – Zadanie 3 (★): Szyfr słownikowy (szyfr Cezara)
#
# Zbuduj SŁOWNIK, który każdej literze a–z przypisuje literę o 3 pozycje dalej:
#     {"a": "d", "b": "e", ..., "x": "a", "y": "b", "z": "c"}
# oraz słownik odwrotny do deszyfrowania.
#
# Program wczytuje tryb ("s" – szyfruj, "d" – deszyfruj) i tekst.
# Tekst zamień na małe litery; znaki spoza a–z (spacje, cyfry, ą, ę…) przepisz bez zmian.
#     s, "Ala ma kota"   ->  dod pd nrwd
#
# Wskazówki: alfabet masz w stałej ALPHABET; indeks (i + SHIFT) % 26 „zawija” alfabet.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
SHIFT = 3

# TODO: Twój kod poniżej
cipher = {ALPHABET[i]: ALPHABET[(i + SHIFT) % 26] for i in range(26)}
decipher = {v: k for k, v in cipher.items()}

mode = input().strip()
text = input().strip()

if mode == "s":
    translated = ''.join(cipher.get(c, c) for c in text.lower())
elif mode == "d":
    translated = ''.join(decipher.get(c, c) for c in text.lower())

print(translated)

