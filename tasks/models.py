from django.db import models


class Task(models.Model):
    """Read/write model for the `tasks` table created by the Laravel migration.

    `managed = False` so Django never tries to create, alter, or drop this table;
    Laravel owns the schema.
    """

    STATUS_TODO = "TODO"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_DONE = "DONE"
    STATUS_OVERDUE = "OVERDUE"

    id = models.BigAutoField(primary_key=True)
    project_id = models.BigIntegerField()
    assigned_to = models.BigIntegerField()
    created_by = models.BigIntegerField()
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20)
    priority = models.CharField(max_length=10)
    due_date = models.DateField()
    created_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(null=True)

    class Meta:
        managed = False
        db_table = "tasks"

    def __str__(self) -> str:
        return f"Task#{self.id} ({self.status})"
