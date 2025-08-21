import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def prepare_data(data):
    sales_data = data.get("sales", [])
    profit_data = data.get("profit", [])
    equity_data = data.get("equity", [])
    X = []
    y_sales = []
    y_profit = []
    y_roe = []

    for i in range(len(sales_data) - 1):
        if i + 3 <= len(sales_data):
            X.append([
                sales_data[i],
                profit_data[i],
                equity_data[i]
            ])
            y_sales.append(calculate_compound_growth(
                sales_data[i], sales_data[i + 2], 3))
            y_profit.append(calculate_compound_growth(
                profit_data[i], profit_data[i + 2], 3))
            y_roe.append(np.mean(equity_data[i:i + 3]))

    if not X:
        return None, None, None, None

    X = np.array(X)
    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    return X, y_sales, y_profit, y_roe


def calculate_compound_growth(initial, final, years):
    if initial == 0 or years == 0:
        return 0
    return ((final / initial) ** (1 / years) - 1) * 100


def train_xgboost_model(X, y):
    if X is None or len(X) < 2:
        return None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    model = xgb.XGBRegressor(
        objective='reg:squarederror', random_state=42)
    model.fit(X_train, y_train)
    return model


def analyze_financials(data):
    X, y_sales, y_profit, y_roe = prepare_data(data)

    empty = {
        k: "%"
        for k in [
            "sales_growth_3yr", "sales_growth_5yr", "sales_growth_10yr",
            "profit_growth_3yr", "profit_growth_5yr", "profit_growth_10yr",
            "roe_3yr", "roe_5yr", "roe_10yr"
        ]
    }

    if X is None:
        return empty, [], []

    model_sales = train_xgboost_model(X, y_sales)
    model_profit = train_xgboost_model(X, y_profit)
    model_roe = train_xgboost_model(X, y_roe)

    if not all([model_sales, model_profit, model_roe]):
        return empty, [], []

    latest_data = np.array([[
        data["sales"][-1],
        data["profit"][-1],
        data["equity"][-1]
    ]])

    latest_data = StandardScaler().fit(X).transform(latest_data)

    def pred_or_percent(cond, model, multiplier=1):
        return model.predict(latest_data)[0] * multiplier if cond else "%"

    metrics = {
        "sales_growth_3yr": pred_or_percent(len(data["sales"]) >= 4,
                                            model_sales),
        "sales_growth_5yr": pred_or_percent(len(data["sales"]) >= 6,
                                            model_sales, 1.5),
        "sales_growth_10yr": pred_or_percent(len(data["sales"]) >= 11,
                                             model_sales, 2),
        "profit_growth_3yr": pred_or_percent(len(data["profit"]) >= 4,
                                             model_profit),
        "profit_growth_5yr": pred_or_percent(len(data["profit"]) >= 6,
                                             model_profit, 1.5),
        "profit_growth_10yr": pred_or_percent(len(data["profit"]) >= 11,
                                              model_profit, 2),
        "roe_3yr": pred_or_percent(len(data["equity"]) >= 4, model_roe),
        "roe_5yr": pred_or_percent(len(data["equity"]) >= 6, model_roe),
        "roe_10yr": pred_or_percent(len(data["equity"]) >= 11, model_roe)
    }

    pros = []
    cons = []
    name = data.get("company_name", "Company")

    for metric, value in metrics.items():
        if value == "%":
            continue
        years = metric[-4:-2]
        if value > 10:
            if "sales" in metric:
                pros.append(
                    f"{name}'s median sales growth is {value:.1f}% of "
                    f"last {years} years"
                )
            elif "profit" in metric:
                pros.append(
                    f"{name} has delivered good profit growth of "
                    f"{value:.1f}%"
                )
            elif "roe" in metric:
                pros.append(
                    f"{name} has a good return on equity (ROE) track "
                    f"record: {years} Years ROE {value:.1f}%"
                )
        elif value < 10:
            if "sales" in metric:
                cons.append(
                    f"{name} has delivered a poor sales growth of "
                    f"{value:.1f}% over past {years} years"
                )
            elif "roe" in metric:
                cons.append(
                    f"{name} has a low return on equity of {value:.1f}% "
                    f"over last {years} years"
                )

    return metrics, pros[:3], cons[:3]
