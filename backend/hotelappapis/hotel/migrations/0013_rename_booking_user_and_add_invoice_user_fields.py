import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


def ensure_invoice_fields_are_populated(apps, schema_editor):
    Invoice = apps.get_model('hotel', 'Invoice')
    if Invoice.objects.filter(customer_in_booking_id__isnull=True).exists():
        raise RuntimeError(
            'Populate Invoice.customer_in_booking_id and Invoice.user before '
            'making these fields required.'
        )
    if Invoice.objects.filter(user__isnull=True).exists():
        raise RuntimeError(
            'Populate Invoice.customer_in_booking_id and Invoice.user before '
            'making these fields required.'
        )


class Migration(migrations.Migration):

    dependencies = [
        ('hotel', '0012_booking_user_id_alter_booking_room_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RenameField(
            model_name='booking',
            old_name='user_id',
            new_name='user',
        ),
        migrations.AddField(
            model_name='invoice',
            name='customer_in_booking_id',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                to='hotel.bookingdetail',
            ),
        ),
        migrations.AddField(
            model_name='invoice',
            name='user',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='invoices',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AddField(
            model_name='user',
            name='phone',
            field=models.CharField(max_length=15, null=True, unique=True),
        ),
        migrations.RunPython(
            ensure_invoice_fields_are_populated,
            migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='invoice',
            name='customer_in_booking_id',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='hotel.bookingdetail',
            ),
        ),
        migrations.AlterField(
            model_name='invoice',
            name='user',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='invoices',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
