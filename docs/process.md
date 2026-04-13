# ⚙️ Agent Instruction — Task Execution Process

This document describes how the agent should take tasks from the plan and execute them step by step.

---

## 📖 Step 1 — Read Documentation

Before starting, the agent must read:

1. `SPEC.md` — project technical specification
2. `docs/overview.md` — project description, architecture, stack
3. `docs/plan.md` — list of all tasks and their statuses

This is mandatory, even if the agent has worked on the project before — documents may be updated.

---

## 🔍 Step 2 — Choose a Task

Find in `docs/plan.md` the **first task from the top** with status `ToDo`.

Selection rules:
- Tasks are executed strictly in order (TASK-01, TASK-02, ...)
- Cannot take a task if the previous one is not yet `Done`
- If all tasks are `Done` — work is complete, inform the user

---

## ✏️ Step 3 — Change Status to `InProgress`

In the file `docs/plan.md` change the status of the selected task:

```
**Status:** `ToDo`
```
→
```
**Status:** `InProgress`
```

Save the file.

---

## 🛠️ Step 4 — Execute the Task

Execute the task strictly according to its description and Definition of Done.

General rules when executing:

### 📝 Working with code
- Read existing files before modifying them
- Make changes incrementally — don't rewrite files entirely without need
- Don't add functionality not described in the task
- Don't refactor code outside the scope of the task
- Don't add comments and docstrings to code that wasn't changed

### 🧱 Architectural constraints (from SPEC.md)
- Only Python + aiogram + httpx/requests — no extra libraries
- Polling, not webhook
- No database, no state storage
- Configuration — only through environment variables

### ✅ Check Definition of Done
After completing the task — go through each DoD point and ensure it's complete.

---

## ✅ Step 5 — Change Status to `Done`

In the file `docs/plan.md` change the task status:

```
**Status:** `InProgress`
```
→
```
**Status:** `Done`
```

Save the file.

---

## 🔁 Step 6 — Repeat

Return to **Step 2** and take the next task.

---

## 🚫 What the agent should not do

- Don't take the next task before completing the current one
- Don't change task status to `Done` without completing all DoD points
- Don't modify `docs/plan.md` except to change task status
- Don't create new tasks in the plan without explicit user request
- Don't change architecture or stack without user agreement
- Don't skip the documentation reading step

---

## 📌 Quick checklist for each task

```
[ ] Read SPEC.md, overview.md, plan.md
[ ] Found first task with ToDo status
[ ] Changed status to InProgress
[ ] Completed task according to description
[ ] Checked each Definition of Done point
[ ] Changed status to Done
[ ] Ready for next task
```
