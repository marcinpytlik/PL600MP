# Instructor notes — Exercise 9

Czas sugerowany: 65 min (dostosuj do grupy). Cel: Hazard 555k, tax cache 24h, webhook i referral.

## Scenariusz
- 5 min: przedstaw kontekst i oczekiwany artefakt, nie pokazuj odpowiedzi.
- 40 min: praca w grupach 3–5 osób, zapis założeń i decyzji.
- 10 min: demonstracja: Narysuj staging, retry, dead-letter i transakcję; zasymuluj timeout po zapisie.
- 10 min: porównanie rozwiązań i omówienie kryteriów odbioru.

## Pytania i pułapki
Jak odróżnić pełny snapshot od delty? Co zrobić z cache podczas awarii?

Nie przetrzymuj danych podatkowych w logach; nie ponawiaj POST bez klucza idempotencji.

## Ocena
Reimport bez duplikatów; wygasły cache usunięty; błędy zgłoszone managerowi; referral bez częściowego zapisu.

Oceń 0–2 za pokrycie wymagań, uzasadnienie, bezpieczeństwo/NFR oraz testowalność. Pokaż [rozwiązanie](README.md) dopiero po dyskusji. Demonstracja w tenant wymaga przygotowania środowiska; alternatywa bez tenant: tablica, diagram i symulacja danych syntetycznych.

