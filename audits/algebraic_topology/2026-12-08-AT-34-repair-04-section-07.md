# AT-34 — audyt naprawczy sekcji 7

Migawka 50148790508c05cba7c499ed5a3f6974d30403b3; sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex; blob przed 382a27b35f1a566307ef2d32f7dc4ad3d291295d, po 6d997404493b4ffef4f5419867a2d2954cfaf6bc. Odczytano całą treść sekcji 7, w tym trzy dowody, dwie definicje, trzy uwagi. Wstępny inwentarz semantyczny: system lokalny, monodromia, łańcuchy i kołańcuchy, izomorfizmy kompleksów, porównanie z (ko)homologią grupy, acykliczność, zgodność iloczynu kubkowego oraz rozgraniczenie teorii dyskretnej i topologicznej. Nie jest to manifest pokrycia P2.

## Poprawki (28 lokalnych podmian)
1. Jawne oznaczenia pierścienia, nakrycia i wybranego podniesienia.
2. Definicja działania, wolność, tranzytywność i zgodność z nakryciem.
3. Topologia ilorazu, rzut, włókna oraz dowód lokalnej trywializacji.
4. Dobre określenie transportu, homotopia, addytywność i składanie.
5. Jawne powiązanie monodromii z konwencją kanonicznego BG.
6. Dziedziny sympleksów, ścian i zakres indeksów.
7. Typowanie różniczki łańcuchowej.
8. Addytywność i konwencja stopni ujemnych.
9. Typowanie koróżniczki.
10. Dobre określenie sumy we wspólnym włóknie.
11. Jawne hipotezy twierdzenia o kompleksach.
12. Uzasadnienie orbit wolnych generatorów singularnych.
13. Zakres naturalności porównania.
14. Rozróżnienie generatora od dowolnego łańcucha.
15. Jawna bijekcja na składnikach sumy prostej.
16. Jawne porównanie koróżniczki ze zmianą włókna.
17. Jawne mapy systemów lokalnych i naturalność.
18. Dokładność w stopniu zero i po zmianie kategorii.
19. Właściwa zależność dla Tor i jawne uzasadnienie naturalności.
20. Rozróżnienie warunku algebraicznego od równoważnego warunku topologicznego dla nakryć CW.
21. Dobre określenie parowania włókien i zgodność z transportem.
22. Pełne typowanie topologicznego iloczynu.
23. Jawne wskazanie systemu, w którym działa transport.
24. Pełny dowód Leibniza z indeksami, przypadki zerowe i przejście na kohomologię.
25. Jawna mapa rezolucji bar do łańcuchów singularnych, w tym degeneracje.
26. Zgodność konkretnego porównania z wcześniej zdefiniowanym.
27. Rozróżnienie kołańcuchów singularnych, Hom i funkcji bar.
28. Ujednolicenie oznaczeń w końcowym wzorze.

## Zależności i kontrola
Sprawdzono konwencję AT-13 thm:bar-BG-v6 w końcowym fragmencie dowodu (identyfikacja pi1 przez odwrotność monodromii). Potwierdzono istnienie celów AT-04 thm:uniwersalne-nakrycie i thm:podnoszenie-nakrycie (blob c121a2d27a0a95276f4cfdc0dbe512fd38261c2f); pełny odczyt dokładnych hipotez tych twierdzeń oraz Hurewicza i Whiteheada przed zaliczeniem stabilizacji. Potwierdzono też treść KAT-24 cat:lem:total-acyclic, w szczególności pierwszą ćwiartkę, znak totalizacji i wariant kołańcuchowy. Nie wykonywano ponownego audytu sekcji 5–6. Kontrola statyczna: 51 etykiet w tej samej kolejności, 22 bloków proof, poprawne zagnieżdżenie; sekcje 1–6 identyczne znakowo. Cele zewnętrzne sekcji: thm:bar-BG-v6, thm:uniwersalne-nakrycie, thm:podnoszenie-nakrycie; kwalifikowane: KAT-24::cat:thm:tor-balanced, KAT-23::cat:cor:resolution-homotopy-equivalence. Łącznie 7/7 sekcji odczytanych naprawczo, 22/22 dowodów, 107 lokalnych podmian z czterech partii. To nie jest czysta stabilizacja. Bez CLI pilotażu, CI, PDF, integracji i statusów. Następnie pierwsza stabilizacja sekcji 1–2, w tym pełny odczyt nowych celów i mapa jednostek semantycznych; dalsze partie osobno. Odbiór rachunków poza środowiskami przy ścieżce 1+1. Pełne przeszukanie archiwów i końcowy odbiór źródeł zewnętrznych otwarte.
