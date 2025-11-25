# Azure Document Intelligence Tests

Project for testing Azure Document Intelligence (OCR) using Azure Key Vault.

## Workflow Diagram

```mermaid
sequenceDiagram
    participant Script as Python Script
    participant AzureAD as Azure AD
    participant Firewall as IP Firewall
    participant KeyVault as Key Vault
    participant DocIntel as Document Intelligence

    Note over Script: Load .env configuration
    
    Script->>AzureAD: 1. Authenticate with Service Principal<br/>(CLIENT_ID, CLIENT_SECRET, TENANT_ID)
    AzureAD-->>Script: Access Token
    
    Script->>Firewall: 2. Request to Key Vault<br/>(with Access Token)
    
    alt IP Address Allowed
        Firewall->>KeyVault: Forward request
        KeyVault->>KeyVault: Verify token & permissions
        KeyVault-->>Script: 3. Return secrets<br/>(endpoint URL, API key)
        
        Script->>Firewall: 4. Request to Document Intelligence<br/>(with API key + document)
        
        alt IP Address Allowed
            Firewall->>DocIntel: Forward request
            DocIntel->>DocIntel: Process document with OCR<br/>(prebuilt-read model)
            DocIntel-->>Script: 5. Return OCR result
            Script->>Script: Display result
        else IP Address Blocked
            Firewall-->>Script: ❌ 403 Forbidden<br/>(IP not in allowlist)
            Note over Script: Error: Cannot connect to<br/>Document Intelligence
        end
        
    else IP Address Blocked
        Firewall-->>Script: ❌ 403 Forbidden<br/>(IP not in allowlist)
        Note over Script: Error: Cannot connect to<br/>Key Vault
    end
```

### Workflow Steps:

1. **Authentication** - Script authenticates to Azure AD using Service Principal credentials
2. **IP Filtering (Key Vault)** - Azure firewall checks if client IP is allowed to access Key Vault
3. **Secret Retrieval** - If IP is allowed, script retrieves Document Intelligence endpoint and API key from Key Vault
4. **IP Filtering (Document Intelligence)** - Azure firewall checks if client IP is allowed to access Document Intelligence
5. **OCR Processing** - If IP is allowed, document is sent for analysis and OCR results are returned

### Security Note:
Both Key Vault and Document Intelligence can have IP filtering enabled. Your public IP address must be added to the firewall rules of both services for the script to work properly.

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
python3 -m venv .venv && .\.venv\Scripts\Activate.ps1
```

**CMD:**
```cmd
python3 -m venv .venv && .\.venv\Scripts\activate.bat
```

**Bash (Linux/Mac):**
```bash
python3 -m venv .venv && source .venv/bin/activate
```

### 2. Install Dependencies

#### Using pip
**PowerShell:**
```powershell
pip install -r requirements.txt
```

**Bash (Linux/Mac):**
```bash
pip install -r requirements.txt
```

#### Using uv
**PowerShell:**
```powershell
uv install -r requirements.txt
```

**Bash (Linux/Mac):**
```bash
uv install -r requirements.txt
```

### 3. Configuration

Copy the `.env.example` file as `.env` and fill it with your own data:

**PowerShell:**
```powershell
Copy-Item .env.example .env
```

**Bash (Linux/Mac):**
```bash
cp .env.example .env
```

Then edit `.env` and fill in:
- `CLIENT_ID` - Application ID (Service Principal)
- `CLIENT_SECRET` - Application secret
- `TENANT_ID` - Azure AD tenant ID
- `KEY_VAULT_NAME` - Key Vault name
- `PATH_TO_DOCUMENT` - Path to document for analysis

**IMPORTANT:** The `.env` file contains sensitive data and is ignored by Git!

## Usage

**PowerShell:**
```powershell
python3 analyze-doc.py
python3 test-kv.py
```

**Bash (Linux/Mac):**
```bash
python3 analyze-doc.py
python3 test-kv.py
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

## Troubleshooting
- Ensure your public IP is added to the firewall rules of both Key Vault and Document Intelligence.

```bash
Inner error: {
    "code": "ForbiddenByFirewall"
}
```

- Verify that the Service Principal has the necessary permissions to access Key Vault and Document Intelligence.

```bash
Inner error: {
    "code": "ForbiddenByRbac"
}
```

## License
This project is licensed under the MIT License. See the LICENSE file for details. Feel free to use and modify the code as you wish.
