# Laboratoria — scenariusze demonstracyjne

Wymagania: [środowisko](ENVIRONMENT-SETUP.md). Wszystkie wyniki oczekiwane, nie wykonane. Użyj danych fikcyjnych.

## Lab 1 — Poznanie klienta
1. Przeczytaj [rozwiązanie](../Solutions/Exercise01/README.md).
2. Przygotuj testowy przypadek i wykonaj: Zademonstruj wyszukanie raportu rocznego i komunikatu inwestorskiego; zapisz datę i URL.
3. Sprawdź przypadek negatywny: Nie zbieraj prywatnych danych kontaktowych. Nie przypisuj firmie preferencji chmurowej bez źródła.
4. Oczekiwany rezultat: Trzy role zarządcze, źródła finansowe, segmenty działalności, lokalizacje, kultura, technologia i trzy pytania na spotkanie.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 2 — Projekt koncepcyjny
1. Przeczytaj [rozwiązanie](../Solutions/Exercise02/README.md).
2. Przygotuj testowy przypadek i wykonaj: Na tablicy narysuj przepływ Case → Work Order; pokaż workbook i macierz 18 wymagań.
3. Sprawdź przypadek negatywny: Nie utożsamiaj dashboardu z procesem proactive maintenance; nie zakładaj licencji RSO ani voice.
4. Oczekiwany rezultat: Wszystkie 18 wymagań mają decyzję, kryterium odbioru i właściciela pytania.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 3 — Przegląd projektu
1. Przeczytaj [rozwiązanie](../Solutions/Exercise03/README.md).
2. Przygotuj testowy przypadek i wykonaj: Porównaj Req 7 z diagramem i fit-gap; zaproponuj mierzalne kryterium.
3. Sprawdź przypadek negatywny: Nie oceniaj wyglądu zamiast pokrycia wymagań; odróżnij ryzyko od błędu.
4. Oczekiwany rezultat: Lista mocnych stron, minimum trzy uwagi z uzasadnieniem, jedna niejasność wymagania.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 4 — Model danych
1. Przeczytaj [rozwiązanie](../Solutions/Exercise04/README.md).
2. Przygotuj testowy przypadek i wykonaj: Narysuj ERD; dodaj głównego gościa oraz dwóch gości i trzy zgody.
3. Sprawdź przypadek negatywny: Nie zapisuj jednego zdjęcia per wizyta; nie przechowuj surowej telemetrii bez oceny kosztów.
4. Oczekiwany rezultat: Każdy uczestnik ma własne zdjęcie i zgodę; tylko główny ma urządzenie; wizyty turystyczne bez Opportunity.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 5 — Architektura aplikacji
1. Przeczytaj [rozwiązanie](../Solutions/Exercise05/README.md).
2. Przygotuj testowy przypadek i wykonaj: Pokaż model-driven mobile offline profile, canvas i architekturę synchronizacji na diagramie.
3. Sprawdź przypadek negatywny: Nie zakładaj dostępności API offline; nie traktuj ukrycia pola jako autoryzacji.
4. Oczekiwany rezultat: Test offline/online, recepcja nie odczytuje sprzedaży, SMS nie wysyła się podwójnie.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 6 — Kompozycja i ALM
1. Przeczytaj [rozwiązanie](../Solutions/Exercise06/README.md).
2. Przygotuj testowy przypadek i wykonaj: Omów import MVP w sandboxie, diagram zależności solutions i konflikt ostatniego miejsca.
3. Sprawdź przypadek negatywny: Nie importuj niezweryfikowanego ZIP do produkcji; nie rezerwuj miejsca przez niesynchronizowany licznik.
4. Oczekiwany rezultat: Dwie równoległe rezerwacje ostatniego miejsca: jedna wygrywa; wdrożenie core przed feature.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 7 — Power Automate
1. Przeczytaj [rozwiązanie](../Solutions/Exercise07/README.md).
2. Przygotuj testowy przypadek i wykonaj: Porównaj synchroniczny plug-in i cloud flow; zasymuluj powtórne przetwarzanie paczki.
3. Sprawdź przypadek negatywny: Pending nie oznacza idempotencji; synchroniczność nie rozwiązuje wszystkich konfliktów.
4. Oczekiwany rezultat: Powtórka importu nie tworzy duplikatów; konflikt allowance nie daje ujemnego salda; deductible widoczny po zapisie.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 8 — Bezpieczeństwo
1. Przeczytaj [rozwiązanie](../Solutions/Exercise08/README.md).
2. Przygotuj testowy przypadek i wykonaj: Testuj jako sprzedawca, manager, recepcjonista i dwóch użytkowników portalu.
3. Sprawdź przypadek negatywny: Nie myl Security Role z Column Security Profile; nie używaj flow jako blokady zapisu.
4. Oczekiwany rezultat: Negatywne testy API i UI: brak obcych wizyt, brak samodzielnego rabatu, brak sprzedaży dla recepcji.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 9 — Integracje
1. Przeczytaj [rozwiązanie](../Solutions/Exercise09/README.md).
2. Przygotuj testowy przypadek i wykonaj: Narysuj staging, retry, dead-letter i transakcję; zasymuluj timeout po zapisie.
3. Sprawdź przypadek negatywny: Nie przetrzymuj danych podatkowych w logach; nie ponawiaj POST bez klucza idempotencji.
4. Oczekiwany rezultat: Reimport bez duplikatów; wygasły cache usunięty; błędy zgłoszone managerowi; referral bez częściowego zapisu.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 10 — Dynamics 365
1. Przeczytaj [rozwiązanie](../Solutions/Exercise10/README.md).
2. Przygotuj testowy przypadek i wykonaj: Pokaż Quick View, przykład BPF i formularz Work Order; omów ograniczenia wersji.
3. Sprawdź przypadek negatywny: Nie traktuj legacy Process Stage jako aktualnego źródła BPF; nie obiecuj self-booking bez sprawdzenia konfiguracji.
4. Oczekiwany rezultat: Każde z 20 wymagań ma kategorię, decyzję i test; funkcje zależne od licencji potwierdzone w tenant.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Lab 11 — Power Virtual Agents / Copilot Studio
1. Przeczytaj [rozwiązanie](../Solutions/Exercise11/README.md).
2. Przygotuj testowy przypadek i wykonaj: Pokaż diagram kanałów i granice tożsamości; przetestuj pytanie o cudzy Case.
3. Sprawdź przypadek negatywny: Nie udostępniaj wewnętrznego SharePoint anonimowo; nie ufaj identyfikatorowi sprawy od użytkownika.
4. Oczekiwany rezultat: Cena z autorytatywnego źródła, odmowa dostępu do obcego Case, handoff z transkryptem po zgodzie.
5. Zapisz PASS/FAIL/BLOCKED, datę, środowisko, zrzut lub log bez danych osobowych.

## Cleanup
Usuń rekordy testowe, wyłącz flows i połączenia, usuń tymczasowe środowisko po zgodzie administratora.
