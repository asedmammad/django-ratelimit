from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('django_ratelimit', '0003_add_unique_constraint'),
    ]

    operations = [
        migrations.AddIndex(
            model_name='exceededlimitrecord',
            index=models.Index(
                fields=['user_agent', 'ip_address', 'username', 'path_info'],
                name='idx_rate_limit_lookup'
            ),
        ),
    ]
