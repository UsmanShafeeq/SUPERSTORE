import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from django.db.models import Sum


class DashboardConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()

    async def disconnect(self, close_code):
        pass

    async def send_data(self):
        data = await sync_to_async(self.get_stats)()
        await self.send(json.dumps(data))

    def get_stats(self):
        from .models import Sale

        total_sales = Sale.objects.aggregate(total=Sum("sales"))["total"] or 0
        total_orders = Sale.objects.count()

        return {
            "total_sales": total_sales,
            "total_orders": total_orders,
        }

    async def receive(self, text_data):
        await self.send_data()
