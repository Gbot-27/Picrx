"""PERSON 1: Flask server. Run: python app.py  ->  http://localhost:5000  (doctor page: /doctor)"""
import os
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, jsonify, render_template, request, Response
import db
from contract import validate_plan, normalize_plan
from reader.gemini_reader import read_prescription
from reminders.rules import build_reminders
from voice.tts import speak
from voice.scripts import medicine_script, MEAL_QUESTION

app = Flask(__name__)


@app.get("/")
def patient():
    return render_template("patient.html")


@app.get("/doctor")
def doctor():
    return render_template("doctor.html")


@app.post("/api/scan")
def scan():
    f = request.files.get("image")
    data, mime = (f.read(), f.mimetype) if f else (b"", "image/jpeg")
    plan = normalize_plan(read_prescription(data, mime))
    errors = validate_plan(plan)
    if errors:
        return jsonify({"error": errors}), 422
    return jsonify({"plan_id": db.save_plan(plan), "plan": plan})


@app.get("/api/plan/<int:pid>")
def plan_get(pid):
    plan, meals = db.get_plan(pid)
    return (jsonify({"plan": plan, "meals": meals}), 200) if plan else (jsonify({"error": "not found"}), 404)


@app.post("/api/plan/<int:pid>/meal")
def meal(pid):
    body = request.get_json()
    plan, meals = db.set_meal(pid, body["slot"], body["status"])
    rem = build_reminders(plan, meals)
    for r in rem:
        r["at"] = r["at"].strftime("%H:%M") if r["at"] else None
    return jsonify({"reminders": rem})


@app.get("/api/script/<int:pid>/<int:idx>")
def script(pid, idx):
    plan, _ = db.get_plan(pid)
    lang = request.args.get("lang", "en")
    return jsonify({"text": medicine_script(plan["medicines"][idx], lang), "question": MEAL_QUESTION[lang]})


@app.post("/api/speak")
def speak_route():
    body = request.get_json()
    audio = speak(body["text"], body.get("lang", "en"))
    return Response(audio, mimetype="audio/mpeg") if audio else (jsonify({"mock": True, "text": body["text"]}), 200)


@app.get("/api/doctor/requests")
def doctor_requests():
    return jsonify(db.pending_requests())


@app.post("/api/doctor/requests/<int:rid>/approve")
def doctor_approve(rid):
    db.approve(rid, request.get_json() or {})
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
