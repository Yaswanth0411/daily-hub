from decimal import Decimal

from django.db import migrations, models


def minutes_to_hours(apps, schema_editor):
    DailyTask = apps.get_model("planner", "DailyTask")
    for task in DailyTask.objects.all():
        task.planned_hours = Decimal(str(round(task.planned_minutes / 60, 2)))
        if task.planned_hours < Decimal("0.25"):
            task.planned_hours = Decimal("0.25")
        task.save(update_fields=["planned_hours"])


class Migration(migrations.Migration):

    dependencies = [
        ("planner", "0002_alter_restrictionlog_options_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="dailytask",
            name="planned_hours",
            field=models.DecimalField(
                decimal_places=2,
                default=Decimal("1.00"),
                help_text="How many hours you plan to spend on this task each day.",
                max_digits=4,
            ),
        ),
        migrations.RunPython(minutes_to_hours, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="dailytask",
            name="planned_minutes",
        ),
    ]
