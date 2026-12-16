"""FastAPI app for Saathi.

Owns the HTTP routes and starts the scheduler on startup.

TODO (26 Dec):
- POST /whatsapp      Twilio webhook: incoming WhatsApp messages and photos -> agent
- GET  /family/{id}   data for the dashboard (schedule, dose log, appointments)
- POST /demo/advance  fast-forward the clock when DEMO_MODE=true
- start scheduler.py on app startup
"""
