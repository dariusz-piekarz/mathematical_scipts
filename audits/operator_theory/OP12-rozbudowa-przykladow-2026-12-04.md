# OP12 — rozbudowa przykładów i cross-check AF31, 04.12.2026

Commit źródłowy 206f4d6d436b8bfdd8ec30b50584d95f4d0fdec7, blob 4f89bc7e4324359d9d03d7e1ec345203d42bfa0d.

Porównano fragment archiwum AF31 dotyczący Dunforda: konstrukcja konturu, definicja całki normowej, niezależność wyboru konturu i kiełka, homomorfizm zachowujący jednostkę, zgodność z wielomianami i rezolwentą, holomorficzne odwzorowanie widma, przykład eksponenty i funkcji wymiernych zachowane i rozwinięte. Oba aliasy AF31 do OP12 zachowane. Materiał C* wymaga osobnego odbioru OP13.

Dodano przykład E3 na operatorze K=2P+Q z OP11, wykorzystując jego jawną rezolwentę. Całkowanie po dwóch rozłącznych okręgach, uzasadniona zamiana konturu i wzory Cauchy'ego dają f(K)=f(0)(I-P)+f(2)P+f'(2)Q. Obliczono eksponentę, jej jawną obustronną rezolwentę, widmo {1,e²}, przykład g(z)=z(z-2) z g(K)=2Q mimo zerowania g na widmie oraz odzyskano rzut Riesza P. Uzupełnienie istniejącej teorii, bez nowego działu. Zaktualizowano komentarz o aliasach.

Kontrola statyczna: 532 wiersze, 9 unikalnych etykiet, bilans środowisk, 17 wystąpień ref (brakujące: 0), odsyłacz LA-18::thm:lin18-analytic-calculus: cel istnieje. Nie uruchomiono lokalnej kompilacji, nie odebrano CI/PDF. Licznik czystych stabilizacji 0/2. Przyszłe odsyłacze CA: indeks i cykle, twierdzenie i wzory Cauchy'ego także dla pochodnych, usuwalne osobliwości, rozwinięcia Laurenta i deformacja konturu; pozostają w planie 30f67f9, bez fikcyjnych etykiet.
