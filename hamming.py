def codifica_hamming(mesaj):
    m = len(mesaj)
    # Calculăm câți biți de paritate (r) sunt necesari: 2^r >= m + r + 1
    r = 0
    while (2 ** r) < (m + r + 1):
        r += 1

    lungime_totala = m + r
    # Folosim indexare de la 1 (poziția 0 o ignorăm)
    cod = [0] * (lungime_totala + 1)

    # Punem biții mesajului pe pozițiile care NU sunt puteri ale lui 2
    idx_mesaj = 0
    for poz in range(1, lungime_totala + 1):
        if (poz & (poz - 1)) != 0:  # nu este putere a lui 2
            cod[poz] = int(mesaj[idx_mesaj])
            idx_mesaj += 1

    # Calculăm biții de paritate (paritate pară) pe pozițiile puteri ale lui 2
    for i in range(r):
        poz_paritate = 2 ** i
        paritate = 0
        for poz in range(1, lungime_totala + 1):
            if poz & poz_paritate:
                paritate ^= cod[poz]
        cod[poz_paritate] = paritate

    return ''.join(str(cod[i]) for i in range(1, lungime_totala + 1)), r


def main():
    mesaj = input("Introdu mesajul format din biți (ex: 1011): ").strip()

    if not mesaj or any(c not in '01' for c in mesaj):
        print("Eroare: Mesajul trebuie să conțină doar caracterele 0 și 1.")
        return

    cod_transmis, nr_paritate = codifica_hamming(mesaj)
    print(f"Mesaj inițial: {mesaj}")
    print(f"Număr biți de paritate adăugați: {nr_paritate}")
    print(f"Mesaj codificat (de transmis): {cod_transmis}")


if __name__ == "__main__":
    main()
