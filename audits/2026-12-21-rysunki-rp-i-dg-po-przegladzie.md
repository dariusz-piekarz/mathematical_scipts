# Ilustracje RP i DG po przeglądzie

Baza kontroli: `d479a4798e519f34a09fba07127866752c26458c`.
Wejścia tego sprawdzenia bez zmian na bazie integracji `271c31e9feb907b19c7eedecbda6e3461cf6e760`.
Dla zakresu RP2-07, RP3-07, RP4-21/26/27 i DG-02/14 źródła TeX nie
uległy zmianie. Rozliczenie dotyczy ilustracji czytnika.

- RP4-21: przy przykładzie dwóch grup o różnych liczebnościach. Zależność
  posterioru od liczebności wyznaczona z sumy precyzji. Przy n = 4 i 64
  średnie są równe 12 i 234/17. Przedziały normalne centralne mają masę
  posteriorową 0,95 przy ustalonych hiperparametrach. Sprawdzono 128 stanów.
- RP4-27: dwa statyczne Q–Q dla 192 symulowanych pomiarów, surowych
  i po odjęciu znanych w symulacji średnich grupowych. Osobna
  standaryzacja; wspólne osie i pozycje (i + 1/2)/192. Odchylenie RMS od
  przekątnej dla tej konkretnej próby to 0,2614 i 0,0755. Nie jest to test.
- RP4-26: obecny wykres doboru pasma umieszczono przy `thm:kde-bias-var`;
  dane, rozkład i kod numeryczny KDE bez zmian.
- RP2-07: gdy h = 1, położenie przedziału jest jednoznaczne. RP3-07:
  przy T−t = 0 wartości nie zależą od liczby prób. Test dokładnej
  równości tablic i ponownej aktywacji sterowania.
- DG-02: przy `fig:komutator-przeplywow` zachowano oryginalny TikZ i
  dodano czterokrokową drogę z dokładnym przesunięciem ±t², stałą skalą,
  zamianą kolejności i funkcją zmniejszenia kroku o połowę. Test 256
  kombinacji kroku i kolejności.
- DG-14: zastąpiono trzy nieporównywalne wizualnie panele jedną osią
  procentowego odchylenia od πr²; pokazano też iloraz przez r² i
  granicę −K/12. Test 900 wartości i granicy dla małego promienia.

Chromium: właściwe osadzenia w czytniku na 320, 412 i 1024 px;
zmiany liczebności, sterowanie klawiaturą, oba Q–Q, przestawienie KDE
oraz oba wykresy DG. Warunkowa dostępność dwóch kontrolek sprawdzona
w widoku mobilnym. Bez kompilacji PDF i bez awansu audytów rozdziałów.
