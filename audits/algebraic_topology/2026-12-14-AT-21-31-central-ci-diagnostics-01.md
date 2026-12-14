# AT-21–31 — naprawy techniczne po CI 49392780524

Przebieg af9219ae8a2cecf1108eb32de74237879eb539d8: ALG-I wszystkie regresje, kompilacja modularna i monolityczna, automatyczny PDF/log PASS (job 152021181468, artefakt 16808753237), oględziny PDF otwarte. AT audyt strukturalny FAIL (152021181460), resolver FAIL (152021180909), AT regresje i PDF pominięte.

Resolver: poprawiono 6 kwalifikowanych atlasref w AT-26 i AT-29. AT-09/11/26 -> TOP-09/11/26, GA-14 -> ALG-14 według PREFIX w latex_parser.py. Wszystkie cele etykiet potwierdzone w rzeczywistych źródłach, bez zmiany matematyki, etykiet i semantyki odsyłaczy.

Audytor: sześć fałszywych alarmów w AT-25 i AT-28. Każdy z sześciu kontekstów rzeczywiście opisuje mapę współrzędnych (lokalna kula, mapy rozdmuchania, submersja, lokalne współrzędne funkcji z izolowanym punktem krytycznym). Zachowano wszystkie źródła tych rozdziałów i istniejącą bramkę, dodano wąskie wyjątki na dokładnej pięciowierszowej treści i ścieżce; zmiana kontekstu lub nowy przypadek nadal wymaga odbioru. Testy pozytywne i negatywne dodano do istniejącej wykonywanej suity audytora. Nie nadano PASS przed uruchomieniem.

Siedem ostrzeżeń terminologicznych jest odrębną kolejką (tensorowanie, Dual); bez usuwania ostrzeżeń i bez przejmowania AT-33. Zachowano bloby trzech wspólnych modułów i wejścia ALG; ponowny wrapper tylko AT i resolver, bez ponawiania zgodnego ALG-I. Nie zmieniano ITER6 ani ochrony produkcyjnej. Rejestry bieżących blobów AT-26/29 oraz kontrola PDF nadal wymagają końcowego uzgodnienia.
