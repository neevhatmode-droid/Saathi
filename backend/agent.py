"""Claude agent loop for Saathi.

Holds the system prompt and runs the tool-use loop with Claude Sonnet 5.5.
Tools live in backend/tools/, one file per tool.

TODO (26 Dec):
- SYSTEM_PROMPT: warm, simple Hinglish, short replies for an elderly parent
- run_agent(message, image=None) -> reply text
- register tools: read_prescription, send_whatsapp, save_schedule, log_dose,
  find_slots, book_appointment, add_to_calendar
"""
