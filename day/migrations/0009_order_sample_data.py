from django.db import migrations
import datetime


def create_sample_orders(apps, schema_editor):
    Order = apps.get_model('day', 'Order')
    if Order.objects.exists():
        return

    sample_orders = [
        Order(
            order_number='ORD-1001',
            customer_name='Suresh Kumar',
            status='Delivered',
            total_amount=1450.00,
            items_count=3,
            order_date=datetime.date.today() - datetime.timedelta(days=2),
            delivery_date=datetime.date.today() - datetime.timedelta(days=1),
        ),
        Order(
            order_number='ORD-1002',
            customer_name='Meena R.',
            status='Shipped',
            total_amount=760.50,
            items_count=2,
            order_date=datetime.date.today() - datetime.timedelta(days=1),
            delivery_date=datetime.date.today() + datetime.timedelta(days=1),
        ),
        Order(
            order_number='ORD-1003',
            customer_name='Arun P.',
            status='Pending',
            total_amount=320.75,
            items_count=1,
            order_date=datetime.date.today(),
            delivery_date=None,
        ),
        Order(
            order_number='ORD-1004',
            customer_name='Priya S.',
            status='Cancelled',
            total_amount=210.00,
            items_count=1,
            order_date=datetime.date.today() - datetime.timedelta(days=3),
            delivery_date=None,
        ),
    ]
    Order.objects.bulk_create(sample_orders)


def delete_sample_orders(apps, schema_editor):
    Order = apps.get_model('day', 'Order')
    Order.objects.filter(order_number__in=['ORD-1001', 'ORD-1002', 'ORD-1003', 'ORD-1004']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('day', '0008_order'),
    ]

    operations = [
        migrations.RunPython(create_sample_orders, delete_sample_orders),
    ]
