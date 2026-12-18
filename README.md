# Rebuilding Notion — A Python Task Manager

Yunseo Kim · KENTECH · EF1003 Data Literacy Foundation

I studied how I use a Notion to-do database and recreated the core workflow in a Python console.

## Run locally

Download task_manager.py into a new folder. Open a terminal in that folder and run:

```sh
python task_manager.py
```

Use Python 3.8 or newer. No additional packages are required. On Windows you can also use `py task_manager.py`.

## Try it

1. Select **1** and add two tasks with different due dates in YYYY-MM-DD format. Press Enter to skip optional fields.
2. Select **3** and mark one task as Done.
3. Select **2 → 2** to see only the unfinished task. Select **2 → 3** to see both tasks in date order.
4. Exit with **0** and restart from the same folder to check that both tasks are still there.

The program stores tasks in tasks.json in the current working directory. Keep this file private.

## What I tested

| Test | Observed behavior |
| --- | --- |
| Enter 2026-10-42 | The program rejects the date and prompts again. |
| Mark a task Done | The task disappears from the checklist and stays in the calendar list. |
| Restart the program | Saved tasks and their statuses are restored. |

The calendar is a sorted text list. A future version could include a monthly grid and overdue reminders.

Workflow reference: [Notion](https://www.notion.com/).
