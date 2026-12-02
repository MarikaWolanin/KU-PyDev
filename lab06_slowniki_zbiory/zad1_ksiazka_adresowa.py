# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej

while True:
    command = input().split()
    if command[0] == "dodaj":
        name, phone = command[1], command[2]
        contacts[name] = phone
        print(f"Zapisano {name}")
    elif command[0] == "szukaj":
        name = command[1]
        phone = contacts.get(name)
        if phone:
            print(phone)
        else:
            print("Brak kontaktu")
    elif command[0] == "usuń":
        name = command[1]
        if name in contacts:
            del contacts[name]
            print(f"Usunięto {name}")
        else:
            print("Brak kontaktu")
    elif command[0] == "lista":
        for name, phone in sorted(contacts.items()):
            print(f"{name}: {phone}")
    elif command[0] == "koniec":
        break
    