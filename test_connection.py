import os
import tableauserverclient as TSC
from dotenv import load_dotenv

load_dotenv()

server_url = os.getenv("TABLEAU_SERVER_URL")
site_id = os.getenv("TABLEAU_SITE_ID")
token_name = os.getenv("TABLEAU_TOKEN_NAME")
token_secret = os.getenv("TABLEAU_TOKEN_SECRET")

tableau_auth = TSC.PersonalAccessTokenAuth(
    token_name=token_name,
    personal_access_token=token_secret,
    site_id=site_id
)

server = TSC.Server(server_url, use_server_version=True)

try:
    with server.auth.sign_in(tableau_auth):
        print("Successfully connected to Tableau Cloud!")

        workbooks, pagination = server.workbooks.get()

        print("\nAvailable workbooks:")

        for workbook in workbooks:
            print(f"- {workbook.name}")

except Exception as error:
    print("Connection failed:")
    print(error)