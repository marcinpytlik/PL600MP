# Przygotowanie środowiska

1. Uzgodnij z administratorem dedykowany sandbox/training tenant i region. Potwierdź dostępność Dataverse, Power Apps, Power Automate, Power Pages, Copilot Studio oraz wymaganych aplikacji Dynamics 365.
2. Przygotuj oddzielne konta maker, sales small/large, manager, reception, portal A/B; nie testuj bezpieczeństwa jako System Administrator.
3. Zaloguj się do make.powerapps.com i make.powerautomate.com, wybierz środowisko, sprawdź możliwość utworzenia solution. Włącz wymagane funkcje tylko po akceptacji administratora.
4. Sprawdź źródło i zawartość Allfiles/SecuritySystem_1_0_0_0.zip przed importem; importuj do izolowanego sandboxa, sprawdź dependencies, connection references, environment variables i cloud flows przed aktywacją. Nie używaj prawdziwych endpointów.
5. Utwórz testowe rekordy, sprawdź role, wykonaj smoke test. Usuń dane i środowisko zgodnie z polityką.

Nie potwierdzono dostępności konkretnego tenant ani licencji. Wariant awaryjny: workbook, Mermaid i papierowe scenariusze. Dokumentacja: https://learn.microsoft.com/power-platform/admin/
