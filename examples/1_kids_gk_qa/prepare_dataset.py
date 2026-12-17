"""Write the kids' general-knowledge dataset in the JSONL layout Ianvs reads (question/answer)."""
import json
from pathlib import Path

TEST = [
    ("Who was India's first Prime Minister?", "Jawaharlal Nehru|Nehru"),
    ("How many prime numbers are there below 100?", "25|twenty-five"),
    ("What is the capital of India?", "New Delhi|Delhi"),
    ("How many continents are there on Earth?", "7|seven"),
    ("Which planet is known as the Red Planet?", "Mars"),
    ("What is the national animal of India?", "tiger"),
    ("How many days are there in a leap year?", "366"),
    ("Who wrote India's national anthem, Jana Gana Mana?", "Rabindranath Tagore|Tagore"),
    ("What is the largest ocean on Earth?", "Pacific"),
    ("Which gas do plants take in from the air to make food?", "carbon dioxide|CO2"),
    ("What is 12 multiplied by 12?", "144"),
    ("How many sides does a hexagon have?", "6|six"),
    ("At what temperature in Celsius does water boil at sea level?", "100"),
    ("Which is the longest river in India?", "Ganga|Ganges"),
    ("Who was the first person to walk on the Moon?", "Neil Armstrong|Armstrong"),
    ("What is the largest planet in our solar system?", "Jupiter"),
    ("Who is called the Father of the Nation in India?", "Mahatma Gandhi|Gandhi"),
    ("What is the square root of 81?", "9|nine"),
    ("How many players does one cricket team have on the field?", "11|eleven"),
    ("What is the smallest prime number?", "2|two"),
    ("In which year did India become independent?", "1947"),
    ("What is the national bird of India?", "peacock|peafowl"),
    ("How many bones are there in an adult human body?", "206"),
    ("What is the chemical formula of water?", "H2O"),
    ("Which is the fastest land animal?", "cheetah"),
    ("How many minutes are there in 3 hours?", "180"),
    ("Who was the first woman Prime Minister of India?", "Indira Gandhi"),
    ("What is the sum of the numbers from 1 to 10?", "55"),
    ("Which planet is closest to the Sun?", "Mercury"),
    ("How many hours are there in one week?", "168"),
]
# single-task learning always loads a train file; an LLM doesn't train, so this is a placeholder
TRAIN = [("What colour is the sky on a clear day?", "blue")]

def write(rows, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for q, a in rows:
            f.write(json.dumps({"question": q, "answer": a}) + "\n")

if __name__ == "__main__":
    root = Path("dataset/kids_gk_qa")   # run from the repo root
    write(TRAIN, root / "train_data/data.jsonl")
    write(TEST, root / "test_data/data.jsonl")
    print(f"wrote {len(TEST)} test questions to {root}")
