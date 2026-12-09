# The whole desk in one run, the clean-up, and exam day

Learner materials for Module 10 (the final lesson) of Microsoft Azure AI Fundamentals (AI-901).

## Files in this folder

- `task.md` — Your final hands-on task: run Dale Prescott's case through every app in your `juniper-desk` folder (`triage_message.py`, `voicemail_to_text.py`, `describe_bag_photo.py`, `ask_desk_agent.py`), then follow the clean-up checklist so your Azure account finishes completely clean.
- `clean-up-checklist.md` — Step-by-step checklist (steps 0 to 5) to verify your deployments and agents in Microsoft Foundry, delete `rg-juniper-desk`, purge the soft-deleted Foundry resource from Azure's 48-hour hold, sign the Azure CLI out with `az logout`, and remove `.env` while keeping your Python code.
- `exam-map.md` — Complete map of the AI-901 study guide (`aka.ms/AI901-StudyGuide`, skills measured as of April 15, 2026) showing both halves (40–45% AI concepts and capabilities; 55–60% implementing AI solutions with Microsoft Foundry), where each objective was taught in the course, and how Sam Whitaker's five desk workloads map to the exam.
- `exam-day-checklist.md` — Practical checklist for booking, the week before, online exam room setup, exam-day clock and rules (45 minutes exam time / 65 minutes seat time, passing score 700, no guessing penalty, unscheduled breaks, closed Microsoft Learn), retakes, and certification validity.

## Prerequisites

Run `task.md` inside your existing `juniper-desk` folder with the virtual environment active and `az login` signed in, BEFORE running `clean-up-checklist.md`. Deleting the resource group cannot be undone.
