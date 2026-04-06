from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [('accounts', '0001_initial'), ('bookings', '0001_initial'), ('marketplace', '0001_initial')]
    operations = [
        migrations.CreateModel(
            name='Review',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('rating', models.PositiveSmallIntegerField()),
                ('comment', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('booking', models.OneToOneField(on_delete=models.deletion.CASCADE, related_name='review', to='bookings.booking')),
                ('customer', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='reviews_given', to='accounts.user')),
                ('provider', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='reviews_received', to='accounts.user')),
                ('service', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='reviews', to='marketplace.service')),
            ],
        ),
    ]
