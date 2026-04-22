"""Flip eligible tasks to OVERDUE.

Eligibility:
- due_date is strictly before today
- status is not DONE and not already OVERDUE
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from tasks.models import Task


class Command(BaseCommand):
    help = "Mark tasks past their due date (and not DONE) as OVERDUE."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Report how many tasks would change without writing.",
        )

    def handle(self, *args, **options) -> None:
        today = timezone.now().date()

        qs = Task.objects.filter(due_date__lt=today).exclude(
            status__in=[Task.STATUS_DONE, Task.STATUS_OVERDUE]
        )

        count = qs.count()

        if options["dry_run"]:
            self.stdout.write(
                self.style.WARNING(f"[mark_overdue] dry-run: would update {count} task(s).")
            )
            return

        if count == 0:
            self.stdout.write("[mark_overdue] Nothing to do.")
            return

        with transaction.atomic():
            updated = qs.update(status=Task.STATUS_OVERDUE, updated_at=timezone.now())

        self.stdout.write(
            self.style.SUCCESS(f"[mark_overdue] {updated} task(s) flipped to OVERDUE.")
        )
