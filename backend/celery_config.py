from celery import Celery
from celery.schedules import crontab


def make_celery(app):
    """
    Create and configure a Celery instance for the Flask application.
    """
    redis_url = app.config.get("REDIS_URL", "redis://localhost:6379/0")

    celery = Celery(
        app.import_name,
        broker=redis_url,
        backend=redis_url,
    )

    # Load Flask configuration into Celery
    celery.conf.broker_connection_retry_on_startup = True

    # Run every Celery task inside the Flask application context
    # so that database and Flask extensions work correctly.
    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask

    # Schedule background tasks using Celery Beat
    celery.conf.beat_schedule = {
        # Send daily trek reminder at 8:00 AM
        "daily-trek-reminder": {
            "task": "tasks.send_daily_reminders",
            "schedule": crontab(hour=8, minute=0),
        },
        # Send monthly activity report on the first day of every month at 9:00 AM
        "monthly-activity-report": {
            "task": "tasks.send_monthly_report",
            "schedule": crontab(hour=9, minute=0, day_of_month=1),
        },
    }

    # Set timezone for scheduled tasks
    celery.conf.timezone = "Asia/Kolkata"

    return celery