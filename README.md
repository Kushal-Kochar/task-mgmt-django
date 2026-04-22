# Overdue Task Service (Django)

A tiny Django app whose only job is to mark tasks `OVERDUE` in the shared MySQL database owned by the Laravel API.

Rules implemented by `mark_overdue`:

- A task whose `due_date` is strictly before today and whose `status` is not `DONE` or `OVERDUE` gets flipped to `OVERDUE`.
- The command is idempotent: running it twice is safe, the second run is a no-op.

Overdue transition rules (cannot go back to `IN_PROGRESS`, only admin can close) are enforced on the Laravel side where writes actually happen, per the assignment.

## Requirements

- Python 3.10+
- MySQL 8 (same database the Laravel app uses)

## Setup

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env   # edit values
```

No migrations are needed – the model is `managed = False`. The table is created by Laravel.

## Run the job

```bash
python manage.py mark_overdue
```

Output example:

```
[mark_overdue] 2 task(s) flipped to OVERDUE.
```

Flags:

- `--dry-run` – just prints how many tasks would be updated.

## Scheduling

Run every hour (or however often you like). Examples:

Linux crontab:

```
0 * * * * cd /opt/overdue-service && /opt/overdue-service/venv/bin/python manage.py mark_overdue >> /var/log/mark_overdue.log 2>&1
```

Windows Task Scheduler: run `python manage.py mark_overdue` on a schedule, working directory set to this repo.

On Render / Railway: configure a **cron job** service pointing at the same command.

## Environment (`.env`)

```
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=0

DB_NAME=task_manager
DB_USER=root
DB_PASSWORD=
DB_HOST=127.0.0.1
DB_PORT=3306
```

These must point at the same database used by the Laravel backend.

## Push to your personal GitHub

This folder is a **complete** project (clone and run after `pip install`). Create an empty repo on GitHub, then:

```bash
git init
git add .
git commit -m "Initial commit: Django overdue worker"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

If this folder still lives inside the assignment bundle, see the parent’s `GITHUB_PERSONAL_REPOS.md` for the full three-repo workflow.
