import pandas as pd
import numpy as np
import random
from datetime import datetime

# ------------------------
# 乱数固定
# ------------------------
np.random.seed(42)
random.seed(42)

# ------------------------
# 商品マスタ
# ------------------------
products = [
    ("P001", "ワイヤレスイヤホン", "家電", 8000, 5000),
    ("P002", "ゲーミングマウス", "家電", 4500, 2500),
    ("P003", "モニター", "家電", 28000, 18000),
    ("P004", "電気ケトル", "家電", 6000, 3500),
    ("P005", "緑茶", "飲料", 150, 80),
    ("P006", "コーヒー", "飲料", 180, 90),
    ("P007", "ミネラルウォーター", "飲料", 120, 60),
    ("P008", "ノート", "文房具", 300, 100),
    ("P009", "ボールペン", "文房具", 120, 50),
    ("P010", "デスクチェア", "家具", 15000, 9000),
]

product_df = pd.DataFrame(
    products,
    columns=[
        "ProductID",
        "ProductName",
        "Category",
        "UnitPrice",
        "UnitCost"
    ]
)

# ------------------------
# 顧客マスタ
# ------------------------
prefectures = [
    "東京都","大阪府","愛知県",
    "福岡県","北海道","宮城県",
    "広島県","京都府","兵庫県"
]

customer_types = ["個人", "法人"]

customers = []

for i in range(1, 301):
    customers.append(
        [
            f"C{i:03}",
            f"顧客{i:03}",
            np.random.choice(customer_types, p=[0.8,0.2]),
            random.choice(prefectures)
        ]
    )

customer_df = pd.DataFrame(
    customers,
    columns=[
        "CustomerID",
        "CustomerName",
        "CustomerType",
        "Prefecture"
    ]
)

# ------------------------
# 地域変換
# ------------------------
region_map = {
    "東京都":"関東",
    "大阪府":"関西",
    "京都府":"関西",
    "兵庫県":"関西",
    "愛知県":"中部",
    "福岡県":"九州",
    "北海道":"北海道",
    "宮城県":"東北",
    "広島県":"中国"
}

# ------------------------
# 売上データ5000件
# ------------------------
sales = []

dates = pd.date_range(
    "2025-01-01",
    "2025-12-31",
    freq="D"
)

for i in range(1, 5001):

    order_date = random.choice(dates)

    # 季節性
    seasonal_factor = 1

    if order_date.month in [6, 7, 12]:
        seasonal_factor = 1.4

    customer = customer_df.sample(1).iloc[0]

    product = product_df.sample(1).iloc[0]

    quantity = np.random.poisson(3) + 1

    if random.random() < 0.1:
        quantity *= 3

    sales_amount = (
        product["UnitPrice"]
        * quantity
        * seasonal_factor
    )

    sales.append([
        f"O{i:06}",
        order_date.date(),
        customer["CustomerID"],
        product["ProductID"],
        region_map[
            customer["Prefecture"]
        ],
        quantity,
        product["UnitPrice"],
        product["UnitCost"],
        round(sales_amount)
    ])

sales_df = pd.DataFrame(
    sales,
    columns=[
        "OrderID",
        "OrderDate",
        "CustomerID",
        "ProductID",
        "Region",
        "Quantity",
        "UnitPrice",
        "UnitCost",
        "SalesAmount"
    ]
)

# ------------------------
# CSV出力
# ------------------------
sales_df.to_csv(
    "sales.csv",
    index=False,
    encoding="utf-8-sig"
)

product_df.to_csv(
    "products.csv",
    index=False,
    encoding="utf-8-sig"
)

customer_df.to_csv(
    "customers.csv",
    index=False,
    encoding="utf-8-sig"
)

print("CSV出力完了")
print("sales:", len(sales_df))
print("products:", len(product_df))
print("customers:", len(customer_df))