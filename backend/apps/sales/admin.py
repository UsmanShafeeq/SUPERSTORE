from django.contrib import admin
from .models import Sale


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order_id",
        "order_date",
        "ship_date",
        "customer_name",
        "segment",
        "city",
        "state",
        "category",
        "sub_category",
        "sales",
    )

    list_filter = (
        "segment",
        "region",
        "category",
        "ship_mode",
    )

    search_fields = (
        "order_id",
        "customer_name",
        "product_name",
        "city",
        "state",
    )

    ordering = ("-id",)

    list_per_page = 25
