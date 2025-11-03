# Azure Document Intelligence Tests

Project for testing Azure Document Intelligence (OCR) using Azure Key Vault.

## Project Structure

```
azure-docintel-tests/
├── .venv/                    # Virtual environment (automatically created)
├── python/
│   ├── analyze-doc.py        # Main OCR script
│   └── requirements.txt      # Project dependencies
└── .gitignore               # Files ignored by Git
```

## Installation and Configuration

### 1. Virtual Environment Activation

The environment has been automatically configured by VS Code. Make sure you're using the interpreter from `.venv`:

**PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

**CMD:**
```cmd
.\.venv\Scripts\activate.bat
```

### 2. Install Dependencies

```powershell
pip install -r python/requirements.txt
```

### 3. Configuration

Copy the `.env.example` file as `.env` and fill it with your own data:

```powershell
Copy-Item .env.example .env
```

Then edit `.env` and fill in:
- `CLIENT_ID` - Application ID (Service Principal)
- `CLIENT_SECRET` - Application secret
- `TENANT_ID` - Azure AD tenant ID
- `KEY_VAULT_NAME` - Key Vault name
- `PATH_TO_DOCUMENT` - Path to document for analysis

**IMPORTANT:** The `.env` file contains sensitive data and is ignored by Git!

## Usage

```powershell
python python/analyze-doc.py
```

## Requirements

- Python 3.8 or newer
- Azure account with:
  - Azure Key Vault
  - Azure Document Intelligence (Form Recognizer)
  - Service Principal with appropriate permissions

## Dependencies

- `azure-identity` - Azure authentication
- `azure-keyvault-secrets` - Key Vault access
- `azure-ai-formrecognizer` - Document Intelligence (OCR)
- `azure-core` - Core Azure SDK functionality

## Security

⚠️ **WARNING:** Do not commit files with actual authentication credentials to the repository!

Consider using environment variables or a `.env` file (added to `.gitignore`).
