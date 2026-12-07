# Exercise 9 — Integracje

Moduł 11. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise09%5BPL-600%5D_Evaluate_integration.md). [Wcześniejsza odpowiedź](../../Exercise09%5BPL-600%5D_Evaluate_integration/integration_options_lab.md).

## Wymagania i kontekst
Hazard 555k, tax cache 24h, webhook i referral.

## Wzorce integracyjne
1. Hazard: ustal czy plik jest snapshotem czy deltą; staging, hash, County+ParcelID jako klucz alternatywny, walidacja 555k wejść, przetwarzanie zmian i obsługa usunięć zgodnie z kontraktem. Nie usuwaj rekordów przy niepełnym pliku. Zmierz throughput.
2. Tax: OAuth, odczyt na żądanie, TTL od pobrania, fizyczne usunięcie przed upływem 24h z marginesem i kontrolą opóźnienia; nie zapisuj wartości do logów, audytu ani kopii bez zatwierdzenia warunków retencji. Jeżeli platforma nie pozwala spełnić retencji wszystkich kopii, nie używaj trwałego cache. Przy awarii pokaż niedostępność, nie przeterminowane dane. Każdy problem raportuj managerowi z correlation ID bez payloadu.
3. Webhook: trwały outbox/reconciliation, wersja zmiany, identyfikator zdarzenia, retry tylko przejściowe, DLQ, alert managera, uwierzytelnienie i TLS. Odbiorca deduplikuje POST.
4. Referral: uwierzytelniony endpoint, ReferralId jako idempotency key, normalizacja nazwy i kontrola duplikatów Account. Custom API/plug-in lub transakcyjny changeset dla Account/Opportunity/Team/Task; jeśli flow, jawna saga i kompensacja. Wspólna sieć nie zastępuje autoryzacji. Test awarii po drugim kroku.

## Walidacja
Reimport bez duplikatów; wygasły cache usunięty; błędy zgłoszone managerowi; referral bez częściowego zapisu.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

