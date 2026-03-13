# HEARTBEAT.md

## Periodic Checks (rotate through these 2-4x/day)

1. **Jules Health** - `python3 workflows/jules/status.py`
2. **Cloud Connectivity** - `curl -s -o /dev/null -w "%{http_code}" https://generativelanguage.googleapis.com`
3. **Project Review** - Check `projects/*/README.md` for pending tasks.
4. **System Load** - `uptime` (ensure load stays < 2.0 now that AI is in the cloud).

## When to Notify User

- Jules status script returns errors.
- Gemini API endpoint is unreachable.
- System load spikes > 4.0 (indicates local process runaway).
- Gateway (18789) is unreachable.

## Quiet Hours

23:00 - 08:00 (unless critical)
