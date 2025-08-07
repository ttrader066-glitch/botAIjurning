import os
import datetime
import random

questions = [
    "Co dziś czułeś najintensywniej?",
    "Czy coś Cię zaskoczyło?",
    "Jakie emocje dominowały w Twoim dniu?",
    "Co byś zrobił inaczej?",
    "Czy zauważyłeś jakiś postęp?",
]

def process_audio(path: str) -> str:
    # Symulacja – w realu tu byłaby transkrypcja i analiza AI
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(f"journal_entries/log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{date}] AUDIO: {path}\n")
    return ask_reflective_questions()

def ask_reflective_questions():
    return "\n".join(random.sample(questions, 2))

def daily_summary(user_id: int) -> str:
    log_path = "journal_entries/log.txt"
    if not os.path.exists(log_path):
        return "Brak wpisów."
    with open(log_path, encoding="utf-8") as f:
        lines = f.readlines()
    user_lines = [line for line in lines if str(user_id) in line]
    return f"Dziennik {user_id} zawiera {len(user_lines)} wpisów."