import pandas as pd
import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://bluemutualfund.in/server/api/company.php"


def fetch_financial_data(company_id):
    url = f"{BASE_URL}?id={company_id}&api_key={API_KEY}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for {company_id}: {e}")
        return None


def load_company_ids():
    return pd.read_excel("Nifty100Companies.xlsx")["company_id"].tolist()
