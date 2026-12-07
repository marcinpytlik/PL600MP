# Instructor notes — Exercise 5

Czas sugerowany: 60 min (dostosuj do grupy). Cel: Sales offline, reception kiosk, Power Pages i connector.

## Scenariusz
- 5 min: przedstaw kontekst i oczekiwany artefakt, nie pokazuj odpowiedzi.
- 35 min: praca w grupach 3–5 osób, zapis założeń i decyzji.
- 10 min: demonstracja: Pokaż model-driven mobile offline profile, canvas i architekturę synchronizacji na diagramie.
- 10 min: porównanie rozwiązań i omówienie kryteriów odbioru.

## Pytania i pułapki
Co działa bez internetu? Czy PCF jest granicą bezpieczeństwa?

Nie zakładaj dostępności API offline; nie traktuj ukrycia pola jako autoryzacji.

## Ocena
Test offline/online, recepcja nie odczytuje sprzedaży, SMS nie wysyła się podwójnie.

Oceń 0–2 za pokrycie wymagań, uzasadnienie, bezpieczeństwo/NFR oraz testowalność. Pokaż [rozwiązanie](README.md) dopiero po dyskusji. Demonstracja w tenant wymaga przygotowania środowiska; alternatywa bez tenant: tablica, diagram i symulacja danych syntetycznych.

