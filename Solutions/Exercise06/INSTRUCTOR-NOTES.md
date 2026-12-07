# Instructor notes — Exercise 6

Czas sugerowany: 60 min (dostosuj do grupy). Cel: Rozbudowa MVP ochrony budynków, parking, inspekcje, karty i ALM.

## Scenariusz
- 5 min: przedstaw kontekst i oczekiwany artefakt, nie pokazuj odpowiedzi.
- 35 min: praca w grupach 3–5 osób, zapis założeń i decyzji.
- 10 min: demonstracja: Omów import MVP w sandboxie, diagram zależności solutions i konflikt ostatniego miejsca.
- 10 min: porównanie rozwiązań i omówienie kryteriów odbioru.

## Pytania i pułapki
Core + feature czy jedna solution? Jak obsłużyć kontraktorów i kiosk?

Nie importuj niezweryfikowanego ZIP do produkcji; nie rezerwuj miejsca przez niesynchronizowany licznik.

## Ocena
Dwie równoległe rezerwacje ostatniego miejsca: jedna wygrywa; wdrożenie core przed feature.

Oceń 0–2 za pokrycie wymagań, uzasadnienie, bezpieczeństwo/NFR oraz testowalność. Pokaż [rozwiązanie](README.md) dopiero po dyskusji. Demonstracja w tenant wymaga przygotowania środowiska; alternatywa bez tenant: tablica, diagram i symulacja danych syntetycznych.

