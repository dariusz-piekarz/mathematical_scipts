# L1.5.8b — profil lokalnego runtime (faza A, część 1)

Poprzedni kandydat L1.5.8a dbb9127e4849f345dcbd49f371e0e432ee6cdb5a ma techniczne 3/3 PASS ([CI #46191415757](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191415757)), 1154 testy / 11 sklasyfikowanych pominięć w każdej rundzie; niezależna recenzja nadal pending.

Pierwsza część nowego etapu: czysty walidator deklaratywnego profilu Ollama (bez instalacji i I/O). Własny kod Atlasu nie jest modelem. Jedyny dopuszczony na razie endpoint to literalne http://127.0.0.1:11434/v1/responses. Bez DNS, dowolnego URL, kluczy, fallbacku. Profil zawiera deklarowane wersję runtime, nazwę modelu, SHA-256 artefaktu wag, identyfikator licencji i limity RAM/CPU/czasu/wejścia/wyjścia. Limity są konserwatywnym zakresem walidacji schematu, nie pomiarem sprzętu ani egzekwowaniem zasobów. SHA profilu obejmuje dokładne bajty JSON. Brak pliku konfiguracji użytkownika w repo.

Przejście walidacji oznacza wyłącznie profile_validated. Wszystkie flagi dostępności, weryfikacji offline, modelu, licencji, egzekwowania limitów, wywołania, transferu i wykonania pozostają false. Adapter L1.5.8a nadal blokuje local_model. Lokalny endpoint nie dowodzi braku ruchu wychodzącego. Nie zakładamy, że deklarowane SHA identyfikuje faktycznie załadowane wagi ani że wpisana licencja jest prawdziwa.

Kolejny fragment po stabilizacji: rzeczywisty lokalny preflight w izolacji, kontrola artefaktu i wersji, licencji oraz egzekwowalnych limitów i braku egress. Dopiero potem ograniczony bezstanowy transport Responses bez narzędzi, a następnie pilot LeanFlow/Lemex. Żadne źródło nie jest wysyłane, żadna waga pobierana i żaden model uruchamiany przez ten moduł.

Testy: poprawny profil bez nadania uprawnień, wadliwe bajty i JSON, duplikaty kluczy, ścisły endpoint, typy, limity i nieznane pola. Dane testowe są atrapami, nie zweryfikowanym modelem.

Faza B: wymagamy jawnego tagu modelu (bez niejawnego wyboru domyślnego) i składni trzyczęściowej wersji runtime, opcjonalnie z oznaczeniem wydania przedpremierowego lub kompilacji. To deklaracje, nie dowód pochodzenia; tag może się zmieniać i nie zastępuje SHA. Regresje obejmują również obie domknięte granice limitów i dokładny limit 4096 bajtów.
