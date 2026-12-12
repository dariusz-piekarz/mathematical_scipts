# DA-13/14 — kontrola trwającego odbioru technicznego i zgodności wejść

2026-12-08. Punkt kontrolny 0c7068afe8933d1f92e633521c0fed70a6c4353a. Run 48085685676, job 147545408573, marker cdc8df2368269c4d6879798cb7042fd9a608bfe9. Stan: in_progress, conclusion null; artefakty 0. Kroki według API:

```
Set up job: completed/success
Run actions/checkout@v4: completed/success
Validate explicit CI request and exact checkout: completed/success
Record revision: completed/success
Validate DA manifest only: completed/success
Install TeX: in_progress
Compile DA and its auxiliary-file dependency closure: pending
Run actions/upload-artifact@v4: pending
Post Run actions/checkout@v4: pending
```

Porównanie kompletnych drzew Git markera i punktu kontrolnego (bez obcięcia): 137/137 identycznych blobów w zakresie aktywnych źródeł i entrypointów AA/TG/DA/TR, ich manifestów, latex/, shared/pl/, preambuł aplikacji, aliasów, katalogu renumeracji, parsera i generatora, workflow DA oraz dwóch wskazanych skryptów walidacyjnych. Żadna zmiana w tym zakresie. Jest to kontrola jawnie wskazanego zakresu wejść, nie samodzielny dowód pełnego domknięcia zależności wykonawczych. Po zakończeniu przebiegu ponowić porównanie na aktualnym HEAD przed przypisaniem wyniku.

Szkic DA-14 pozostaje na odebranym blobie 91ce6f379ea10f60b679b69cd49bfe84805edc3e. Nie ma lokalnego checkoutu w środowisku roboczym; rzeczywisty git ls-remote dla ITER6 kończy się błędem DNS (Could not resolve host: github.com). Pełny grep własności Dicksona nadal otwarty. Dostępny workflow DA nie służy do dowolnych wyszukiwań; nie modyfikowano infrastruktury należącej do czatu centralnego. Nie powtarzano kontrolowanych już źródeł ani audytów matematycznych.

Nie nadano formalnego E3/DG-01, nie włączono DA-14, nie uruchomiono dodatkowego CI. Odbiór DA-13 wymaga zakończenia przebiegu, zgodności wejść i oględzin PDF. Pełne wyszukanie właściciela wymaga checkoutu albo lekkiej kontroli w środowisku z checkoutem, bez kolejnej kompilacji TeX.
