from django.db import models


class Sale(models.Model):
    row_id = models.IntegerField()

    order_id = models.CharField(max_length=100)
    order_date = models.DateField()
    ship_date = models.DateField()

    ship_mode = models.CharField(max_length=100)

    customer_id = models.CharField(max_length=100)
    customer_name = models.CharField(max_length=255)

    segment = models.CharField(max_length=100)

    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)

    region = models.CharField(max_length=100)

    product_id = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    sub_category = models.CharField(max_length=100)
    product_name = models.CharField(max_length=500)

    sales = models.DecimalField(max_digits=12, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_id} - {self.product_name}"
