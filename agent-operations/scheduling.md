# Scheduling — Agent Behavior

## Two Date Properties

- **Deadline** — Hard "promise date." Claude CANNOT change without the founder's confirmation.
- **Scheduled** — "Work date." Claude CAN reschedule freely.
- "Reschedule remaining" / "move to tomorrow" = update Scheduled only. Never touch Deadline.

## Scheduling Behavior

- Default: time-block with `start` + `end` based on TIME estimate (or 1 hour default)
- Small tasks (TIME = `> 10`): date-only schedule is OK, slot into gaps
- Always check availability before scheduling — don't double-book

---

For business scheduling preferences (Deep Focus, Promise Rule, priority hierarchy), see `business-operations/operations/scheduling-reference.md`
