from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("django_ratelimit", "0002_exceededlimitrecord_last_blocked_at"),
    ]

    operations = [
        migrations.AddConstraint(
            model_name="exceededlimitrecord",
            constraint=models.UniqueConstraint(
                fields=["user_agent", "ip_address", "username", "path_info"],
                name="unique_rate_limit_record"
            ),
        ),
    ]
