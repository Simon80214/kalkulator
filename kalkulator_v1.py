# kalkulator_v2.py
# Nadogradnja projekta "Kalkulator v1.0" — dodane liste i for petlja

# -----------------------------
# DEFINICIJE FUNKCIJA ("Radnici")
# -----------------------------

def izracunaj_serijski_otpor(r1, r2):
    """Zbraja dva otpornika u seriji"""
    return r1 + r2

def izracunaj_paralelni_otpor(r1, r2):
    """Izračunava paralelni spoj dvaju otpornika"""
    return 1 / ((1 / r1) + (1 / r2))

def izracunaj_sumu_liste(lista_vrijednosti):
    """Prima listu brojeva i vraća njihovu sumu."""
    suma = 0
    for vrijednost in lista_vrijednosti:
        suma += vrijednost
    return suma


# -----------------------------
# ISPIS IZBORNIKA ("Čistač")
# -----------------------------
def ispisi_izbornik():
    print("\n--- KALKULATOR OTPORNIKA v2.0 ---")
    print("  1. Serijski spoj dvaju otpornika")
    print("  2. Paralelni spoj dvaju otpornika")
    print("  3. Izlaz iz programa")
    print("  4. Izračun ukupnog serijskog otpora (N otpornika)")


# -----------------------------
# GLAVNI PROGRAM ("Šef")
# -----------------------------
while True:
    ispisi_izbornik()
    opcija = input("Odaberite opciju (1-4): ")

    if opcija == '1':
        print("\n--- Serijski spoj ---")
        r1 = float(input("Unesite R1 (Ω): "))
        r2 = float(input("Unesite R2 (Ω): "))
        rezultat = izracunaj_serijski_otpor(r1, r2)
        print(f"Ukupni otpor: {rezultat:.4f} Ω")
        input("\nPritisnite Enter za povratak na izbornik...")

    elif opcija == '2':
        print("\n--- Paralelni spoj ---")
        r1 = float(input("Unesite R1 (Ω): "))
        r2 = float(input("Unesite R2 (Ω): "))
        rezultat = izracunaj_paralelni_otpor(r1, r2)
        print(f"Ukupni otpor: {rezultat:.4f} Ω")
        input("\nPritisnite Enter za povratak na izbornik...")

    elif opcija == '3':
        print("\nHvala na korištenju programa. Doviđenja!")
        break

    elif opcija == '4':
        print("\n--- Izračun serijskog otpora (N otpornika) ---")

        # 1. Kreiramo praznu listu
        lista_otpora = []

        # 2. Petlja za unos otpornika
        while True:
            print(f"   Trenutni otpornici u listi: {[f'{x:.2f} Ω' for x in lista_otpora]}")
            unos_str = input("Unesite vrijednost otpora (ili 'kraj' za izračun): ")

            if unos_str.lower() == 'kraj':
                break

            try:
                vrijednost = float(unos_str)
                if vrijednost <= 0:
                    print("GREŠKA: Otpor mora biti pozitivan broj.")
                else:
                    lista_otpora.append(vrijednost)
                    print(f"   -> Dodan otpornik: {vrijednost} Ω")
            except ValueError:
                print("GREŠKA: Unos mora biti broj ili 'kraj'.")

        # 3. Nakon unosa
        if len(lista_otpora) > 0:
            ukupni_otpor = izracunaj_sumu_liste(lista_otpora)
            print(f"\nREZULTAT: Ukupan serijski otpor za {len(lista_otpora)} otpornika je: {ukupni_otpor:.4f} Ω")
        else:
            print("\nNiste unijeli nijedan otpornik. Povratak na izbornik.")

        input("\nPritisnite Enter za povratak na glavni izbornik...")

    else:
        print("Nepostojeća opcija! Pokušajte ponovno.")
