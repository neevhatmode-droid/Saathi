"""APScheduler jobs: dose reminders and missed-dose checks.

With DEMO_MODE=true, reminders fire every 2 minutes so the demo runs fast.

TODO (26 Dec):
- schedule a reminder for each dose time
- if no reply within the window, mark missed and alert FAMILY_PHONE
"""
