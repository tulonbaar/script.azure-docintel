# Azure Document Intelligence Tests

Projekt do testowania Azure Document Intelligence (OCR) z użyciem Azure Key Vault.

## Struktura projektu

```
azure-docintel-tests/
├── .venv/                    # Środowisko wirtualne (automatycznie utworzone)
├── python/
│   ├── analyze-doc.py        # Główny skrypt OCR
│   └── requirements.txt      # Zależności projektu
└── .gitignore               # Pliki ignorowane przez Git
```

## Instalacja i konfiguracja

### 1. Aktywacja środowiska wirtualnego

Środowisko zostało automatycznie skonfigurowane przez VS Code. Upewnij się, że używasz interpretera z `.venv`:

**PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

**CMD:**
```cmd
.\.venv\Scripts\activate.bat
```

### 2. Instalacja zależności

```powershell
pip install -r python/requirements.txt
```

### 3. Konfiguracja

Skopiuj plik `.env.example` jako `.env` i wypełnij go własnymi danymi:

```powershell
Copy-Item .env.example .env
```

Następnie edytuj `.env` i uzupełnij:
- `CLIENT_ID` - ID aplikacji (Service Principal)
- `CLIENT_SECRET` - Sekret aplikacji
- `TENANT_ID` - ID dzierżawy Azure AD
- `KEY_VAULT_NAME` - Nazwa Key Vault
- `PATH_TO_DOCUMENT` - Ścieżka do dokumentu do analizy

**WAŻNE:** Plik `.env` zawiera wrażliwe dane i jest ignorowany przez Git!

## Uruchomienie

```powershell
python python/analyze-doc.py
```

## Wymagania

- Python 3.8 lub nowszy
- Konto Azure z:
  - Azure Key Vault
  - Azure Document Intelligence (Form Recognizer)
  - Service Principal z odpowiednimi uprawnieniami

## Zależności

- `azure-identity` - Uwierzytelnianie w Azure
- `azure-keyvault-secrets` - Dostęp do Key Vault
- `azure-ai-formrecognizer` - Document Intelligence (OCR)
- `azure-core` - Podstawowe funkcje Azure SDK

## Bezpieczeństwo

⚠️ **UWAGA:** Nie commituj pliku z rzeczywistymi danymi uwierzytelniającymi do repozytorium!

Rozważ użycie zmiennych środowiskowych lub pliku `.env` (dodanego do `.gitignore`).
