def pokreni_kviz():
    print("Dobrodošla u Kviz znanja o telekomunikacijama!")
    print("---------------------------------------------")

    bodovi = 0

    # Lista svih pitanja i točnih odgovora
    pitanja = [
        {
            "pitanje": "Što znači kratica LTE?",
            "odgovori": [
                "a) Long Term Evolution",
                "b) Low Transfer Efficiency",
                "c) Line Transmission Error",
            ],
            "tocno": "a",
        },
        {
            "pitanje": "Koji je osnovni medij za bežični prijenos?",
            "odgovori": ["a) Optički kabel", "b) Zrak", "c) Metalna žica"],
            "tocno": "b",
        },
        {
            "pitanje": "Koji sloj OSI modela upravlja adresiranjem i rutiranjem?",
            "odgovori": ["a) Aplikacijski sloj", "b) Mrežni sloj", "c) Fizički sloj"],
            "tocno": "b",
        },
        {
            "pitanje": "Koji protokol koristimo za pouzdani prijenos podataka na internetu?",
            "odgovori": ["a) HTTP", "b) TCP", "c) FTP"],
            "tocno": "b",
        },
        {
            "pitanje": "Koja generacija mobilnih mreža je uvela paketni prijenos podataka?",
            "odgovori": ["a) 2G", "b) 3G", "c) 4G"],
            "tocno": "b",
        },
    ]

    # Petlja kroz sva pitanja
    for p in pitanja:
        print("\n" + p["pitanje"])
        for odgovor in p["odgovori"]:
            print(odgovor)
        unos = input("Tvoj odgovor (a/b/c): ").lower()
        if unos == p["tocno"]:
            print("✅ Točno!")
            print("-" * 30)
            bodovi += 1
        elif unos not in ["a", "b", "c"]:
            print("❌ Krivi unos. Molimo pokušaj ponovno s a/b/c.")
            print("-" * 30)
        else:
            print("❌ Netočno.")

    print(f"\nKraj kviza! Osvojila si {bodovi} od {len(pitanja)} bodova.")


pokreni_kviz()
