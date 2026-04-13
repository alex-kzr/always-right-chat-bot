# MVP Prompts
___
## 1st Iteration
1. Check SPEC.md
2. Describe project in docs/overview.md, be sure to use appropriate emojis for sections and subsections. Only develop MVP part in the project, don't add roadmap items.
3. Create step-by-step task plan in docs/plan.md, breaking down entire project into tasks (identifier, detailed description, definition of done, brief result description, status). Be sure to add at the end tasks for preparing README.md and updating overview.md considering decisions made during development.
4. Write instruction on how agent should take and execute tasks in docs/process.md:
   - read docs
   - take top task with ToDo status from docs/plan.md
   - change task status to InProgress
   - execute task following instructions and so on

## 2nd Iteration
1. Read file docs/process.md
2. Execute it until entire plan is complete

Telegram bot: @xxx

Bot token: xxx

---
# Improvements
## 3rd Iteration
1. Let's add these tasks to docs/plan.md and execute them according to docs/process.md:
   - Add LLM model selection
   - Increase response timeout to 60 seconds
   - Simulate bot typing in Telegram
