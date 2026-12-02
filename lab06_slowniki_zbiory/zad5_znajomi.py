# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej
friends1 = set(input().split())
friends2 = set(input().split())

print(f"Wspólni: {', '.join(sorted(friends1 & friends2))}")
print(f"Wszyscy: {', '.join(sorted(friends1 | friends2))}")
print(f"Tylko pierwszej osoby: {', '.join(sorted(friends1 - friends2))}")
print(f"Tylko jednej z osób: {', '.join(sorted(friends1 ^ friends2))}")

