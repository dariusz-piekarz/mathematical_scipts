# DA — globalny audyt spójności, partia 29 (11.12.2026)

Migawka porównawcza a1b746e59ac226b8961e05cf3dfb9d8465034ec0, ponowne porównanie katalogu i rejestrów na 626a628cec63f0904e01d5bb8488088dfb064dcd; podstawa zapisu ffdb5af5690bc62f5a642863406d6a53362b6be2. Cztery rejestry: po 19 rozdziałów, kolejność ścieżek zgodna z katalogiem DA. Przed zmianą 18/19 zgodnych bieżących blobów we wszystkich rejestrach; jedyna różnica DA-02.

## DA-02
Odczyt obu blobów: 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539 → 09464c8b705e81122d1f1557e03821d7f0276077. Oba 477 elementów split LF. Jedyna różnica w. 122: „Przy tej derywacji to dla każdego” → „Przy tej derywacji dla każdego”. Bez zmian matematyki, etykiet, odsyłaczy i przykładów. Potwierdzenie raportu 21. M/E: candidate_blob aktualny, reviewed_blob i historyczne statusy verified/E3 pozostawione na starym wejściu, semantyczne przejście zapisane, stage technical_acceptance_pending. Inwentarz: bieżący blob aktualny, historyczny techniczny PASS przesunięty do previous_technical_acceptance bez utraty poprzedniego łańcucha. Centralny: CI/PDF stale tylko DA-02, wcześniejsze PASS zachowane w previous. Pozostałe 18 rozdziałów i inne skrypty bez zmian. Statyczna kontrola JS: po odtworzeniu jednego zmienionego rekordu każdy z czterech dokumentów identyczny strukturalnie z wejściem; nie uruchomiono walidatora Python w checkout.

## Zależności i manifest
Top-level dependency_blobs M: 74 wpisy, 51 różni się od bieżącego drzewa (10 wskazań DA-02); E: 15 wpisów, 10 różni się (2 wskazania DA-02). To historyczne wejścia dowodowe, nie aktualizować ich mechanicznie; potrzebne jawne uzgodnienie przejść na podstawie raportów. Nie nadano PASS zależnościom. Manifest 19/19 ścieżek i rozmiarów zgodnych z Git; kolejność zgodna z katalogiem. SHA256 nie przeliczono w tej partii, wykonawczy generator --check pozostaje bramką CI.

Następnie dedykowany marker CI w osobnym commicie (walidator wymaga wyłącznie zmiany markera i dokładnego rodzica), odbiór PDF, rewalidacja kontekstów zależności oraz pełnej aplikacji. Bez zmian TeX i bez ponawiania historycznych audytów.

Zapis ponowiony na 50a39eb06bdbd17969bd36fdf30f1a43f9224374 po odrzuceniu wcześniejszej aktualizacji gałęzi przez równoległy commit. Zachowano bieżące zmiany AM1 w centralnym rejestrze; pozostałe trzy rejestry i źródła DA nie zmieniły się względem poprzedniej podstawy.
