import json
from faker import Faker
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Statistic, DataItem

fake = Faker()


class DashboardConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.dashboard_slug = self.scope['url_route']['kwargs']['dashboard_slug']
        self.room_group_name = f"stats-{self.dashboard_slug}"

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)

        # value
        message = int(data.get("message"))

        # sender (random if empty)
        sender = data.get("sender")
        if not sender or sender.strip() == "":
            sender = fake.name()

        # save to DB
        await self.create_data_item(
            sender=sender,
            message=message,
            slug=self.dashboard_slug
        )

        # broadcast to group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "statistics_message",
                "message": message,
                "sender": sender,
            }
        )

    async def statistics_message(self, event):
        await self.send(text_data=json.dumps({
            "message": event["message"],
            "sender": event["sender"],
        }))

    @database_sync_to_async
    def create_data_item(self, sender, message, slug):
        statistic = Statistic.objects.get(slug=slug)
        return DataItem.objects.create(
            statistic=statistic,
            value=message,
            owner=sender
        )
