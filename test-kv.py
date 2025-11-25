import os
from dotenv import load_dotenv
from azure.identity import ClientSecretCredential
from azure.keyvault.secrets import SecretClient
from azure.core.exceptions import HttpResponseError

# Load environment variables from .env file
load_dotenv()

# --------------------------------------------------------------------
# CONFIGURATION
# --------------------------------------------------------------------
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT_ID = os.getenv("TENANT_ID")
KEY_VAULT_NAME = os.getenv("KEY_VAULT_NAME")
# Używamy nazwy sekretu zdefiniowanej w zmiennych środowiskowych, np. endpointu
SECRET_NAME = os.getenv("ADI_ENDPOINT_SECRET_NAME")

key_vault_url = f"https://{KEY_VAULT_NAME}.vault.azure.net"

try:
    print(f"Authenticating to Azure AD as Service Principal...")
    credential = ClientSecretCredential(
        tenant_id=TENANT_ID,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )

    print(f"Connecting to Key Vault: {key_vault_url}")
    kv_client = SecretClient(vault_url=key_vault_url, credential=credential)

    print(f"Retrieving secret: {SECRET_NAME}...")
    secret_value = kv_client.get_secret(SECRET_NAME).value

    print(f"Successfully retrieved secret.")
    print(f"Value: {secret_value}")

except HttpResponseError as e:
    print(f"\nERROR: Cannot connect to Azure resource.")
    print(f"Check if your IP is added to the Key Vault firewall.")
    print(f"Error details: {e.message}")
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")
