import os
from dotenv import load_dotenv
from azure.identity import ClientSecretCredential
from azure.keyvault.secrets import SecretClient
from azure.core.exceptions import HttpResponseError
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential

# Załaduj zmienne środowiskowe z pliku .env
load_dotenv()

# --------------------------------------------------------------------
# 1. KONFIGURACJA - POBIERANE Z PLIKU .ENV
# --------------------------------------------------------------------
# Dane konta serwisowego (Service Principal)
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT_ID = os.getenv("TENANT_ID")

# Nazwa Key Vault (bez https://...vault.azure.net)
KEY_VAULT_NAME = os.getenv("KEY_VAULT_NAME")

# Nazwy sekretów w Key Vault
ADI_ENDPOINT_SECRET_NAME = os.getenv("ADI_ENDPOINT_SECRET_NAME")
ADI_KEY_SECRET_NAME = os.getenv("ADI_KEY_SECRET_NAME")

# Ścieżka do dokumentu, który chcesz analizować
PATH_TO_DOCUMENT = os.getenv("PATH_TO_DOCUMENT")
# --------------------------------------------------------------------

# Budowanie adresu URL dla Key Vault
key_vault_url = f"https://{KEY_VAULT_NAME}.vault.azure.net"

try:
    print(f"Logowanie do Azure AD jako Service Principal...")
    # 2. Logowanie do Azure AD przy użyciu Service Principal
    credential = ClientSecretCredential(
        tenant_id=TENANT_ID,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )

    print(f"Łączenie z Key Vault: {key_vault_url}")
    # 3. Łączenie się z Key Vault
    kv_client = SecretClient(vault_url=key_vault_url, credential=credential)

    # 4. Pobieranie sekretów (Endpoint i Klucz) z Key Vault
    print(f"Pobieranie sekretu: {ADI_ENDPOINT_SECRET_NAME}...")
    adi_endpoint = kv_client.get_secret(ADI_ENDPOINT_SECRET_NAME).value

    print(f"Pobieranie sekretu: {ADI_KEY_SECRET_NAME}...")
    adi_key = kv_client.get_secret(ADI_KEY_SECRET_NAME).value

    print("Sekrety pobrane pomyślnie.")

    # 5. Łączenie się z Document Intelligence (ADI)
    print(f"\nŁączenie z ADI (Document Intelligence) pod adresem: {adi_endpoint[:30]}...")
    document_analysis_client = DocumentAnalysisClient(
        endpoint=adi_endpoint, 
        credential=AzureKeyCredential(adi_key)
    )

    # 6. Wysyłanie dokumentu do analizy (OCR)
    # Używamy modelu "prebuilt-read" do czystego OCR
    print(f"Wysyłanie dokumentu '{PATH_TO_DOCUMENT}' do analizy OCR...")
    with open(PATH_TO_DOCUMENT, "rb") as f:
        poller = document_analysis_client.begin_analyze_document(
            "prebuilt-read", document=f
        )
    
    # Czekanie na zakończenie analizy
    result = poller.result()

    print("\n--- WYNIK ANALIZY OCR ---")
    # Wyświetlanie pełnej treści rozpoznanej na dokumencie
    print(result.content)
    print("-------------------------")

    # (Opcjonalnie) Możesz też iterować po stronach
    # for page in result.pages:
    #     print(f"--- Strona {page.page_number} ---")
    #     for line in page.lines:
    #         print(f"  {line.content}")

except HttpResponseError as e:
    print(f"\nBŁĄD: Nie można połączyć się z zasobem Azure.")
    print(f"Sprawdź, czy Twoje IP jest dodane do firewalla Key Vault / ADI.")
    print(f"Szczegóły błędu: {e.message}")
except Exception as e:
    print(f"\nWystąpił nieoczekiwany błąd: {e}")