# AT-24 — stabilizacja 2/2 i sceptyczny odbiór

Źródło: commit a7276320f368b4f433083f68fe067c4e7ba2b440, blob e5d25840efb1679698a7ee43c82dcb95636c9549. Ponownie odczytano ten sam blob po raporcie stabilizacji 1 (71da5689743fdf4eed8775ea07ec04ce65a9cd62). Aktualne źródło ITER6 w chwili odczytu: blob 6a35302fc167b7342d3546f751cb4a540ea063f1. Po usunięciu wierszy 993–1114 tekst identyczny z ITER6; 213 historycznych fragmentów poza zakresem.

| Jednostka | Stabilizacja 2 | Sceptyczny odbiór |
|---|---|---|
| def:at-fine-sheaf | PASS | PASS |
| thm:at-fine-compact-acyclic (dowód) | PASS | PASS |
| prz:at-fine-forms (uzasadnienie) | PASS | PASS |

## Stabilizacja 2
- Definicja: rodzina nośników lokalnie skończona jako rodzina podzbiorów lokalnie skończonego pokrycia; suma lokalnych morfizmów skleja się, równość sprawdzalna na źdźbłach. Nie wymaga skończenia wymiaru przestrzeni wektorowych.
- Twierdzenie: lokalne reprezentanty istnieją przez snopifikację presnopu odwrotnego obrazu, po zmniejszeniu otoczenia; zwartość K daje skończony wybór, Hausdorff domkniętość K. Drobność stosuje się do skończonego pokrycia. Poza domkniętym S_j lokalny morfizm daje zerową sekcję, zatem sklejenie z zerem istnieje. Na K składnik u_0 zanika. Porównanie kiełków przez kanoniczny izomorfizm dowodzi surjektywności mapy ograniczenia. Zastosowanie c-soft do Gamma_c zgodne z przyjętym twierdzeniem w sekcji 4.
- Przykład: gładka rozmaitość Hausdorffa o przeliczalnej bazie jest lokalnie zwarta i parazwarta. Grupowanie lokalnie skończonej rodziny nośników daje dla każdej grupy zbiór domknięty zawarty w odpowiednim U_i; nośnik sumy funkcji jest jego podzbiorem. Mnożenie form jest naturalne względem ograniczeń i R-liniowe. Twierdzenie stosuje się dla p>0, także do snopu zerowego.

## Sceptyczny odbiór
Próby obalenia przez nieskończone pokrycie, nakładające się reprezentanty, K puste lub K=X, punkt brzegowy W_j, nieorientowalną rozmaitość oraz stopień q większy od wymiaru nie ujawniają luki: sumy lokalnie skończone, reprezentanty muszą się zgadzać tylko na K, sklejanie odbywa się na otwartych zbiorach W_j i X\\S_j, a orientowalność nie jest potrzebna. Jeśli W_0 jest pusty, można pominąć go i przyjąć u_0=0. Nie utożsamia się acykliczności z iniektywnością; nie twierdzi się też, że przedłużenie globalne t musi mieć zwarty nośnik. To ostatnie nie należy do definicji c-soft. Oparcie o wcześniejsze twierdzenie c-soft jest jawne i bez cyklu z nowymi jednostkami. Nie weryfikowano ponownie źródeł bibliograficznych historycznego twierdzenia. Odbiór przeprowadził ten sam asystent w odrębnym przebiegu, nie jest to zewnętrzna recenzja.

Kontrola statyczna: 122 wiersze nowego bloku, 3/3 etykiety unikatowe w rozdziale, 1/1 lokalny ref rozpoznany, poprawnie zagnieżdżone cztery pary środowisk. Istniejący dowód de Rhama i pozostałe źródło zachowane. Brak nowych korekt.

Status: lokalna matematyka 2+1 PASS. Otwarte formalizacja E3/DG-01 nowych jednostek, rejestry, techniczny odbiór i integracja na aktualnej bazie. Nie uruchomiono ręcznie CI/PDF/resolvera i nie nadano im PASS.
