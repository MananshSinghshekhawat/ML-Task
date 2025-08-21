from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
import json

# Load environment variables from .env
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
)
Session = sessionmaker(bind=engine)


def store_results(company_id, metrics, pros, cons):
    session = Session()
    try:
        data = {
            "company_id": company_id,
            "sales_growth_3yr": metrics.get("sales_growth_3yr"),
            "sales_growth_5yr": metrics.get("sales_growth_5yr"),
            "sales_growth_10yr": metrics.get("sales_growth_10yr"),
            "profit_growth_3yr": metrics.get("profit_growth_3yr"),
            "profit_growth_5yr": metrics.get("profit_growth_5yr"),
            "profit_growth_10yr": metrics.get("profit_growth_10yr"),
            "roe_3yr": metrics.get("roe_3yr"),
            "roe_5yr": metrics.get("roe_5yr"),
            "roe_10yr": metrics.get("roe_10yr"),
            "pros_json": json.dumps(pros) if pros else "[]",
            "cons_json": json.dumps(cons) if cons else "[]"
        }

        session.execute(
            """
            INSERT INTO ml (
                company_id,
                sales_growth_3yr, sales_growth_5yr, sales_growth_10yr,
                profit_growth_3yr, profit_growth_5yr, profit_growth_10yr,
                roe_3yr, roe_5yr, roe_10yr,
                pros_json, cons_json
            ) VALUES (
                :company_id,
                :sales_growth_3yr, :sales_growth_5yr, :sales_growth_10yr,
                :profit_growth_3yr, :profit_growth_5yr, :profit_growth_10yr,
                :roe_3yr, :roe_5yr, :roe_10yr,
                :pros_json, :cons_json
            )
            ON DUPLICATE KEY UPDATE
                sales_growth_3yr = VALUES(sales_growth_3yr),
                sales_growth_5yr = VALUES(sales_growth_5yr),
                sales_growth_10yr = VALUES(sales_growth_10yr),
                profit_growth_3yr = VALUES(profit_growth_3yr),
                profit_growth_5yr = VALUES(profit_growth_5yr),
                profit_growth_10yr = VALUES(profit_growth_10yr),
                roe_3yr = VALUES(roe_3yr),
                roe_5yr = VALUES(roe_5yr),
                roe_10yr = VALUES(roe_10yr),
                pros_json = VALUES(pros_json),
                cons_json = VALUES(cons_json)
            """,
            data
        )

        session.commit()

    except Exception as e:
        print(f"Database error: {e}")
        session.rollback()
    finally:
        session.close()
