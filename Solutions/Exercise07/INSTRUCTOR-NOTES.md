# Instructor notes — Exercise 7

Czas sugerowany: 60 min (dostosuj do grupy). Cel: Cztery scenariusze: approval, allowance, recall 200k+, deductible.

## Scenariusz
- 5 min: przedstaw kontekst i oczekiwany artefakt, nie pokazuj odpowiedzi.
- 35 min: praca w grupach 3–5 osób, zapis założeń i decyzji.
- 10 min: demonstracja: Porównaj synchroniczny plug-in i cloud flow; zasymuluj powtórne przetwarzanie paczki.
- 10 min: porównanie rozwiązań i omówienie kryteriów odbioru.

## Pytania i pułapki
Kiedy wymagamy transakcji? Co jeśli dostawca zatwierdzi po terminie?

Pending nie oznacza idempotencji; synchroniczność nie rozwiązuje wszystkich konfliktów.

## Ocena
Powtórka importu nie tworzy duplikatów; konflikt allowance nie daje ujemnego salda; deductible widoczny po zapisie.

Oceń 0–2 za pokrycie wymagań, uzasadnienie, bezpieczeństwo/NFR oraz testowalność. Pokaż [rozwiązanie](README.md) dopiero po dyskusji. Demonstracja w tenant wymaga przygotowania środowiska; alternatywa bez tenant: tablica, diagram i symulacja danych syntetycznych.

