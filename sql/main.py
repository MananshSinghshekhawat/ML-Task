import logging

import data_fetcher
import db_manager
import ml_analyzer

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def main():
    """
    Load company IDs, fetch their financial data, analyze using ML,
    store results in DB, and log key insights.
    """
    company_ids = data_fetcher.load_company_ids()

    for company_id in company_ids:
        data = data_fetcher.fetch_financial_data(company_id)

        if data:
            metrics, pros, cons = ml_analyzer.analyze_financials(data)
            db_manager.store_results(company_id, metrics, pros, cons)

            print(f"Company ID: {company_id}")
            print("Pros:", "; ".join(pros))
            print("Cons:", "; ".join(cons))


if __name__ == "__main__":
    main()
