from django.db import migrations

def create_sample_cart_items(apps, schema_editor):
    CartItem = apps.get_model('day', 'CartItem')
    Post = apps.get_model('day', 'Post')
    User = apps.get_model('auth', 'User')

    user = User.objects.first()
    products = Post.objects.all()[:3]

    if user and products.exists():
        for product in products:
            CartItem.objects.create(
                user=user,
                product=product,
                quantity=1
            )

def remove_sample_cart_items(apps, schema_editor):
    CartItem = apps.get_model('day', 'CartItem')
    CartItem.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('day', '0011_cartitem'),
    ]

    operations = [
        migrations.RunPython(create_sample_cart_items, remove_sample_cart_items),
    ]
