# Exercise 6 — Kompozycja i ALM

Moduł 8. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise06%5BPL-600%5D_App_Composition.md). [Wcześniejsza odpowiedź](../../Exercise06%5BPL-600%5D_App_Composition/contoso_security_lab.md).

## Wymagania i kontekst
Rozbudowa MVP ochrony budynków, parking, inspekcje, karty i ALM.

## Kompozycja
Kiosk Canvas: check-in/out, QR o ograniczonym czasie ważności i bez PII. Employee model-driven: wizyty tylko w dozwolonych budynkach. Visitor Power Pages: własne wizyty i parking. Manager model-driven: overdue, obciążenie, shifts i inspekcje. Mobile Canvas: inspekcje; Teams Canvas: incydenty; Admin model-driven: access keys i integracja kart. Kontraktorzy: odrębna tożsamość i minimalne uprawnienia. Retencja 90 dni z polityką dla powiązanych rekordów, wyjątków prawnych i kopii. Parking: atomowe przydzielenie konkretnego slotu w dacie, unikatowy klucz i kontrola konfliktu; nie polegać na liczniku odczytanym wcześniej.

```mermaid
flowchart TD
 Core[Core tables and shared components] --> Visitor[Visitor solution]
 Core --> Parking[Parking solution]
 Core --> Access[Access control solution]
 Core --> Inspection[Inspection solution]
 Core --> Incident[Incident solution]
 Visitor --> Portal[Portal solution]
 Parking --> Portal
```
DEV unmanaged, TEST/PROD managed, environment variables, connection references, kontrola zależności i plan odtworzenia. Integracja swipe card przez zatwierdzony gateway lub RPA po sprawdzeniu dostępu na dedykowanym komputerze; retry i audyt.

## Walidacja
Dwie równoległe rezerwacje ostatniego miejsca: jedna wygrywa; wdrożenie core przed feature.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

