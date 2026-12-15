# PicRx — Prescriptions Without Reading (Team HackHive)

Track 02, Unscripted HealthTech Buildathon. Patients who can't read get picture + voice medicine plans that follow their meals; unclear items go to the doctor.

> **Before you commit code:** confirm with the organisers whether work before the event is allowed. Prep (accounts, data, designs) is safe either way.

## Run it (works immediately in MOCK mode, no keys needed)
```
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # add keys later
python app.py                                         # patient: http://localhost:5000   doctor: /doctor
pytest                                                # reminder-rule tests
```
Open it on your phone using your laptop's IP (same Wi-Fi): `http://<laptop-ip>:5000`.

## Who owns what
| Person | Folder / files |
|---|---|
| 1 Lead + backend | `app.py`, `db.py`, `contract.py`, repo, final integration |
| 2 Prescription reader | `reader/gemini_reader.py` |
| 3 Adaption model | `adaption/` (dataset, training, test results for the slides) |
| 4 Patient app + doctor page | `templates/`, `static/` |
| 5 Voice + reminders | `voice/`, `reminders/`, `tests/` |

## Rules of the team
1. **The data contract (`contract.py`) is shared.** Change it only after telling everyone.
2. **Patient screen = no text.** Icons, colours, voice only. Doctor page may have text.
3. **Never guess.** Unclear or skipped-meal cases go to `ask_doctor`.
4. Never commit `.env` or API keys.
5. Work in your own folder; pull before you push.
6. It's a demo prototype, not a clinically validated system.
