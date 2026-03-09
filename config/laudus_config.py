import os
import dotenv

# Load environment logic
dotenv.load_dotenv()

# Authentication config
url = "https://api.laudus.cl/security/login"
default_headers = {
"Content-Type": "application/json",
"Accept": "application/json"
}
payload = {
    'userName': os.environ.get('LAUDUS_USERNAME'),
    'password': os.environ.get('LAUDUS_PASSWORD'),
    'companyVATId': os.environ.get('LAUDUS_COMPANYVATID')
}

# ENDPOINTS
def get_endpoints(date_from,date_to):
    """Returns the dictionary of API URLs and params based on the specified date range"""
    return  {
    "GET_LEDGER": {
        "url":"https://api.laudus.cl/accounting/ledger", 
        "params":{"dateFrom": str(date_from), "dateTo": str(date_to)}
        },
    "GET_BALANCE_SHEET": {
        "url":"https://api.laudus.cl/accounting/balanceSheet/totals", 
        "params":{"dateTo": str(date_to)}
        }
}
