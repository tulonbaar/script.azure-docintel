import os
from dotenv import load_dotenv
from azure.identity import ClientSecretCredential
from azure.keyvault.secrets import SecretClient
from azure.core.exceptions import HttpResponseError
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential

# Load environment variables from .env file
load_dotenv()

# --------------------------------------------------------------------
# 1. CONFIGURATION - LOADED FROM .ENV FILE
# --------------------------------------------------------------------
# Service Principal credentials
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT_ID = os.getenv("TENANT_ID")

# Key Vault name (without https://...vault.azure.net)
KEY_VAULT_NAME = os.getenv("KEY_VAULT_NAME")

# Secret names in Key Vault
ADI_ENDPOINT_SECRET_NAME = os.getenv("ADI_ENDPOINT_SECRET_NAME")
ADI_KEY_SECRET_NAME = os.getenv("ADI_KEY_SECRET_NAME")

# Path to the document you want to analyze
PATH_TO_DOCUMENT = os.getenv("PATH_TO_DOCUMENT")
# --------------------------------------------------------------------

# Build Key Vault URL
key_vault_url = f"https://{KEY_VAULT_NAME}.vault.azure.net"

try:
    print(f"Authenticating to Azure AD as Service Principal...")
    # 2. Authenticate to Azure AD using Service Principal
    credential = ClientSecretCredential(
        tenant_id=TENANT_ID,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )

    print(f"Connecting to Key Vault: {key_vault_url}")
    # 3. Connect to Key Vault
    kv_client = SecretClient(vault_url=key_vault_url, credential=credential)

    # 4. Retrieve secrets (Endpoint and Key) from Key Vault
    print(f"Retrieving secret: {ADI_ENDPOINT_SECRET_NAME}...")
    adi_endpoint = kv_client.get_secret(ADI_ENDPOINT_SECRET_NAME).value

    print(f"Retrieving secret: {ADI_KEY_SECRET_NAME}...")
    adi_key = kv_client.get_secret(ADI_KEY_SECRET_NAME).value

    print("Secrets retrieved successfully.")

    # 5. Connect to Document Intelligence (ADI)
    print(f"\nConnecting to ADI (Document Intelligence) at: {adi_endpoint[:30]}...")
    document_analysis_client = DocumentAnalysisClient(
        endpoint=adi_endpoint, 
        credential=AzureKeyCredential(adi_key)
    )

    # 6. Send document for OCR analysis
    # Using "prebuilt-read" model for pure OCR
    print(f"Sending document '{PATH_TO_DOCUMENT}' for OCR analysis...")
    with open(PATH_TO_DOCUMENT, "rb") as f:
        poller = document_analysis_client.begin_analyze_document(
            "prebuilt-read", document=f
        )
    
    # Wait for analysis to complete
    result = poller.result()

    print("\n--- OCR ANALYSIS RESULT ---")
    # Display full recognized text from document
    print(result.content)
    print("---------------------------")

    # (Optional) You can also iterate through pages
    # for page in result.pages:
    #     print(f"--- Page {page.page_number} ---")
    #     for line in page.lines:
    #         print(f"  {line.content}")

except HttpResponseError as e:
    print(f"\nERROR: Cannot connect to Azure resource.")
    print(f"Check if your IP is added to the Key Vault / ADI firewall.")
    print(f"Error details: {e.message}")
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")