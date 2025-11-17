import sys


def czytaj_linie(nazwa_pliku):
    with open(nazwa_pliku, "r", encoding="utf-8") as f:
        for linia in f:
            yield linia.strip()


def filtruj_logi(gen, poziom):
    for linia in gen:
        if poziom in linia:
            yield linia


def licz_statystyki(gen):
    klucze = ("INFO", "WARNING", "ERROR")
    stat = {k: 0 for k in klucze}
    for linia in gen:
        for k in klucze:
            if k in linia:
                stat[k] += 1
    yield stat


def main(nazwa_pliku):
    lista = [linia.strip() for linia in open(nazwa_pliku, "r", encoding="utf-8")]
    generator = czytaj_linie(nazwa_pliku)
    rozmiar_listy = sys.getsizeof(lista)
    rozmiar_generatora = sys.getsizeof(generator)
    print(f"Rozmiar listy: {rozmiar_listy} B")
    print(f"Rozmiar generatora: {rozmiar_generatora} B")
    stat = next(licz_statystyki(czytaj_linie(nazwa_pliku)))
    print(f"Statystyki: {stat}")
    bledy = list(filtruj_logi(czytaj_linie(nazwa_pliku), "ERROR"))
    print(f"Liczba linii z 'ERROR': {len(bledy)}")


if __name__ == "__main__":
    main("log.txt")