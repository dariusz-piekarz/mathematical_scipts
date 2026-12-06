# HA-02 — aktywacja po dwóch przebiegach CI

Kandydat: blob `9f265df4fa767d49692871fc28f62ce627fc1b76`, dwa przebiegi 46308609995 i 46309378330 (15/15 kroków success każdy). Drugi job 141492053166, artefakt 15329108318. Kontrola wizualna pierwszego PDF obejmowała HA01, HA02 i początek HA03. Dwa przebiegi dotyczyły identycznego kandydata i źródeł relokacji, nie identycznego całego SHA repozytorium.

Aktywacja powtarza operacje z tools/stage_ha02_candidate.py: usunięcie przenoszonych sekcji HA01/04, zachowanie definicji skończonego jądra dla torusa, wpis mastera i katalogu HA02, przekierowanie 9 aliasów historycznych i dodanie 9 aliasów HA. Kandydat zachowany archiwalnie poza katalogiem rozdziałów. Workflow tymczasowego kandydata usunięty po aktywacji, ponieważ wymagał stanu draft. CI integracyjny aktywnej gałęzi pozostaje do sprawdzenia. Rozdział aktywny; status regresji oczekujący.
