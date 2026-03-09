from datetime import datetime

from utils.dates import get_date_range

from config.laudus_config import get_endpoints
from services.ledger_service import fetch_ledger
from services.balance_sheet_service import fetch_balance_sheet
from config.supabase_config import supabase_client


def sync_api():
    """
    Main function to sync accounting data from the Laudus API to the local Supabase instance.
    """
    try:
        # 1. Initialize Supabase PostgREST client
        client = supabase_client()
            
        # 2. Get the latest synchronized date from the database
        last_date_to = client.table("date_range").select("dateTo").order("dateTo", desc=True).limit(1).execute()
        print(last_date_to.data[0]['dateTo'])

        # 3. Calculate the new date range to synchronize (1 month ahead)
        date_from, date_to = get_date_range(last_date_to.data[0]['dateTo'])
        
        # Avoid continuing if the calculated target date is in the future
        if datetime.now().strftime('%Y-%m-%d') < str(date_to):
            print("error de fecha")
            return
            
        # 4. Get the specific endpoints and params for the new date range
        endpoints = get_endpoints(date_from,date_to)
        print(date_from)
        print(date_to)
        print(endpoints)
        endpoint_key = list(endpoints.keys())
        balance_sheet = endpoints[endpoint_key[1]]
        ledger = endpoints[endpoint_key[0]]

        # 5. Fetch balance sheet totals from Laudus API and insert them
        balance_data = fetch_balance_sheet(balance_sheet["url"], balance_sheet["params"])
        print(len(balance_data))
        mapped_balance_data = []

        for item in balance_data:
            mapped_balance_data.append({"account_id": item["accountId"],
                "account_number": item["accountNumber"],
                "account_name": item["accountName"],
                "debit": item["debit"],
                "credit": item["credit"],
                "debit_balance": item["debitBalance"],
                "credit_balance": item["creditBalance"],
                "query_date": balance_sheet["params"]["dateTo"]
                })
                
                ##ledger_data = fetch_ledger(ledger["url"], ledger["params"])
                
                # Note: postgrest-py uses table() or from_() for table selection
                # We'll use table() here to keep it as similar as possible to the older Supabase flow
            

        # Insert balance sheet data into Supabase
        response = client.table("balance_sheet").insert(mapped_balance_data).execute()
        print(response.data)

        # 6. Fetch ledger details starting from the first account number found
        ledger["params"]["accountNumberFrom"] = balance_data[0]["accountNumber"]
        
        print(endpoints)


        ledger_data = fetch_ledger(ledger["url"], ledger["params"])
        print(len(ledger_data))
        mapped_ledger_data = []
        for ledger_item in ledger_data:
            mapped_ledger_data.append({
                        "journalentryid": ledger_item["journalEntryId"],
                        "journalentrynumber": ledger_item["journalEntryNumber"],
                        "date": ledger_item["date"],
                        "accountnumber": ledger_item["accountNumber"],
                        "lineid": ledger_item["lineId"],
                        "description": ledger_item.get("description"),
                        "debit": ledger_item["debit"],
                        "credit": ledger_item["credit"],
                        "currencycode": ledger_item["currencyCode"],
                        "paritytomaincurrency": ledger_item["parityToMainCurrency"],
                        "periodo": date_to
                    })
        # Insert the mapped ledger data into Supabase
        response = client.table("ledger").insert(mapped_ledger_data).execute()
        print(response.data)
    
        # 8. Update the synchronized date range for next execution
        client.table("date_range").insert({"dateTo": str(date_to), "dateFrom": str(date_from)}).execute()

    except Exception as e:
        print("error inesperado", e)
            
if __name__ == '__main__':
    sync_api()

