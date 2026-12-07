# Exercise 5 — Architektura aplikacji

Moduł 7. [Instrukcja oryginalna](../../Instructions/Exercises/Exercise05%5BPL-600%5D_Power_Apps_architecture.md). [Wcześniejsza odpowiedź](../../Exercise05%5BPL-600%5D_Power_Apps_architecture/fabrikam_app_architecture.md).

## Wymagania i kontekst
Sales offline, reception kiosk, Power Pages i connector.

## Architektura aplikacji
Model-driven Sales dla small/large deals z różnymi rolami i offline profile; Canvas Reception dla zdjęć i podpisów per uczestnik; Power Pages dla requestów i statusu. Custom connector do API urządzeń wywoływany przez kontrolowany flow/integrację albo canvas/custom page online, nie zakładaj bezpośredniego działania offline. Synchronizuj minimalne agregaty do Dataverse i testuj konflikty. PCF do mapy, nie do egzekwowania rabatu. Biblioteka komponentów, właściciel ekranów, eksport solutions do Git, kontrola współedycji zależna od aktualnych funkcji. SMS: klucz VisitId + typ przypomnienia, sprawdzenie telefonu, zgody i anulowania. Rabat zatwierdza serwerowa logika z rozdzieleniem obowiązków.

## Walidacja
Test offline/online, recepcja nie odczytuje sprzedaży, SMS nie wysyła się podwójnie.

Status: projekt referencyjny, testy tenant nieprzeprowadzone. [Notatki wykładowcy](INSTRUCTOR-NOTES.md).

