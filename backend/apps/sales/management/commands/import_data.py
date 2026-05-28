import pandas as pd
from django.core.management.base import BaseCommand

from apps.sales.models import Sale
from apps.sales.services.data_cleaner import DataCleaner


class Command(BaseCommand):
    help = "Stable CSV Import Pipeline"

    def handle(self, *args, **kwargs):

        df = pd.read_csv("data/train.csv")

        df = DataCleaner(df).clean()

        df["Order Date"] = pd.to_datetime(df["Order Date"])
        df["Ship Date"] = pd.to_datetime(df["Ship Date"])

        records = df.to_dict(orient="records")

        objs = [
            Sale(
                row_id=row["Row ID"],
                order_id=row["Order ID"],
                order_date=row["Order Date"],
                ship_date=row["Ship Date"],
                ship_mode=row["Ship Mode"],
                customer_id=row["Customer ID"],
                customer_name=row["Customer Name"],
                segment=row["Segment"],
                country=row["Country"],
                city=row["City"],
                state=row["State"],
                postal_code=str(row["Postal Code"]),
                region=row["Region"],
                product_id=row["Product ID"],
                category=row["Category"],
                sub_category=row["Sub-Category"],
                product_name=row["Product Name"],
                sales=row["Sales"],
            )
            for row in records
        ]

        Sale.objects.bulk_create(objs, batch_size=5000)

        self.stdout.write(self.style.SUCCESS(f"SUCCESS: {len(objs)} records imported"))
