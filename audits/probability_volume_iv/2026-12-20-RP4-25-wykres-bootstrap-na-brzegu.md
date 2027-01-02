# RP4-25 — bootstrap odsetka wad na brzegu

Wykres przy przykładzie ex:bootstrap-zero. Źródło LaTeX bez zmian, blob bfad5e5e0586b6a83bd9609740e6c337c4d84220. Baza 46b9b8025408497bae40857bb72e04cec18086fd.

- **Rachunek:** w nieparametrycznym bootstrapie dla próby zero-jedynkowej rozkład warunkowy liczby wad to \(\mathrm{Bin}(n,s/n)\). Rysujemy jego masy bez losowania oraz dokładne kwantyle dyskretne przez odwrócenie dystrybuanty. Przedział podstawowy pokazano bez przycinania do przestrzeni parametrów, zgodnie ze wzorem w rozdziale. Przedział Cloppera–Pearsona oparto na oryginalnym modelu dwumianowym, nie na rozkładzie bootstrapowym.
- **Przypadek brzegowy:** dla \(s=0,n=40\) cała masa bootstrapowa jest w 0 i oba przedziały to \([0,0]\), podczas gdy przedział Cloppera–Pearsona ma górny koniec \(1-0{,}025^{1/40}\), około 8,81%. Także dla innych dopuszczonych \(n\) brak wad daje zdegenerowaną próbę bootstrapową. Degeneracja nie zależy od liczby replik.
- **Kontrole:** 44 pary \(n,s\). Masy i kwantyle sprawdzono niezależnie arytmetyką całkowitą; zweryfikowano oba równania ogonowe CP i wspólną skalę osi. Testy RP IV, rejestracji zasobów i kontraktu przeglądarkowego zakończone. Chromium 1024 i 412 px: jedno osadzenie, zmiana obu kontrolek, słupek 100% w zerze, jednopunktowe przedziały bootstrapowe, zmiana niezerowego przedziału CP i zamknięcie ramki.
- Bez PDF i ponawiania odbioru treści matematycznej. Liczba wpisów w rejestrach wykresów po zmianie: 367.
