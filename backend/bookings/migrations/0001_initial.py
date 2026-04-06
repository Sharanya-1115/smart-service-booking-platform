from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [('accounts', '0001_initial'), ('marketplace', '0001_initial')]
    operations = [
        migrations.CreateModel(
            name='Booking',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('booking_date', models.DateField()),
                ('booking_time', models.TimeField()),
                ('address', models.CharField(max_length=255)),
                ('notes', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('in_progress', 'In Progress'), ('completed', 'Completed'), ('cancelled', 'Cancelled')], default='pending', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('customer', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='customer_bookings', to='accounts.user')),
                ('provider', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='provider_bookings', to='accounts.user')),
                ('service', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='bookings', to='marketplace.service')),
            ],
        ),
    ]
