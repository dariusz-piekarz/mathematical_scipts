# RTPC-29 — audyt naprawczy, partia 1 (15.12.2026)

Podstawa ITER6 6dae83f44bc1094fd057d9fd7d6200a408b5babf, blob 460c3093ed2d629aafb560e92ac99d029018d8ce. Nowy blob b7175f9b8debc1d3bc79ccbc10eaf76a89e85c33. Rejestry: E0, DG-01 pending, brak kandydatów odbioru w inwentaryzacji. Nie przejęto historycznych statusów. Cztery sekcje, dziewięć dowodów, brak formalnego środowiska przykład; pozostały zakres nieodebrany.

| Jednostka | R3 | S3 | Naprawa |
|---|---|---|---|
| Kontekst i dwie generalizacje | PASS po naprawie | PASS po naprawie | Ciało, przedział z przypadkiem jednopunktowym, dual. |
| rtpc:def:vector-rs-ks | PASS po naprawie | PASS po naprawie | Kwantyfikatory RS/KS, średnica, cechowanie, jednoznaczność z lematu Cousina. |
| rtpc:thm:vector-rs-bv i dowód | PASS po naprawie | PASS po naprawie | Wahanie, osobne oszacowania dla dwóch typów, moduł ciągłości i jawne przejście RS–KS. Rozdrobnienie: teleskopowanie, nierówność trójkąta, Cauchy, zupełność, granica niezależna od znaczników. |
| rtpc:thm:bochner-ks i dowód | PASS po naprawie | PASS po naprawie | Realny integrator, miara ze znakiem i wariacja przed użyciem, przypadek a=b, typy funkcji prostych. Aproksymacja L1, dodatnie przyrosty, błąd 4 epsilon, rozkład Jordana i wspólne cechowanie poprawne. |
| Akapit o słabych całkach | PASS po naprawie | PASS po naprawie | Warunek istnienia całki Pettisa, dual dla Gelfanda; brak utożsamiania słabej całki z normową KS. |
| rtpc:thm:vector-measure-integral i dowód | PASS po naprawie | PASS po naprawie | Skończoność wariacji na całej przestrzeni, typ L1 i ciała, jednoznaczne ciągłe liniowe przedłużenie, dopełnienie podziałów, liniowość i gęstość. Dominacja wariacji skalarnej i granica poprawne. |

Zależności odczytane: RTPC-04 9341c0b1629f30630e736782dd10edd5a5bb6bdc (definicja cechowania, Cousin); RTPC-10 6a2152541a224046b85a11986d38876408edacd7 (miara ze znakiem, konwencja końców); RTPC-11 033bdc2e4f1d4d6936d24a9a4348c540cba36b8d (skalarna KS dla dodatniej miary); RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff (Bochner); RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77 (miara wektorowa i wariacja). Nie ponawiano odbioru właścicieli.

Kontrola statyczna: niezmieniona lista etykiet i sekwencja środowisk; tekst od twierdzenia o mierze Stieltjesa funkcji wektorowej do końca identyczny. Dodano jawne odsyłacze do istniejących etykiet. Nie wykonywano CI/PDF ani stabilizacji; brak formalnego awansu E3/DG-01.

**RTPC-29 — Następnie:** audyt naprawczy pozostałej części sekcji 3 (konstrukcja miary, zgodność KS, odwrotna konstrukcja i skoki), trzy jednostki i trzy dowody. Bez ponawiania partii 1.
