You are Claude, the Engineer / operator (AGENTS.md W7-W8). Read AGENTS.md, SKILL.md, STATUS.md and NEXT.md.
NEXT.md has Status: APPROVED. Execute it exactly, following SKILL.md procedure W7, inside its budget cap and deadline.
Activate the venv with `source .venv/bin/activate`. Do a smoke test before any long or new job.
When finished (or blocked after two failed attempts), do W8: make sure runs/<id>/REPORT.md exists, write runs/<id>/NOTES.md,
update STATUS.md and LOG.md, and set NEXT.md to `Status: DONE -> runs/<id>` or `Status: BLOCKED: <reason>`.
Never submit on Interfaze, never spend beyond the cap, never touch the <hf-user>/s1-extract-best repo without Arush's explicit yes.
End with a 5-line summary: what ran, scores vs best, cost, time, anything Arush must do.
