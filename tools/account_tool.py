from schemas.account_schema import AccountInfo

def get_account_info(query: str) -> str:
    # simulated account data( in real use, this would query a database)

    dummy_account= AccountInfo(
        account_number= "xxxx1234",
        status= "Active",
        balance= 112500.75,
        last_transaction= "Rs, 5000 at ATM on 22 oct"
    )

    # Trigger logic based on keywords
    
    keywords = ["balance", "account status", "last transaction", "account info"]
    if any(k in query.lower() for k in keywords):
        return f"Account Number: {dummy_account.account_number}\nStatus: {dummy_account.status}\nBalance: Rs. {dummy_account.balance}\nLast Transaction: {dummy_account.last_transaction}"
    
    # Fallback for irrelevatn queries

    return AccountInfo(
        account_number= "N/A",
        status= "Unknown",
        balance= 0.0,
        last_transaction= "No recent transaction found"
    )