import streamlit as st
import time
import json
import os
import random
import matplotlib.pyplot as plt

# File to store history
HISTORY_FILE = "typing_history.json"

# Load history
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return {}

# Save history
def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

# Sample texts
sample_texts = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing fast requires both accuracy and practice.",
    "Streamlit makes it easy to share Python projects online.",
    "Artificial Intelligence is shaping the future of technology.",
]

# --- APP START ---
st.title("⌨️ Typing Speed Tester")

# Ask for username
history = load_history()
username = st.text_input("Enter your name:")

if username:
    st.success(f"Welcome, {username}!")

    if username not in history:
        history[username] = []

    if st.button("Start Typing Test"):
        sample = random.choice(sample_texts)
        st.write("### Type this text:")
        st.info(sample)

        # Input area
        start_time = time.time()
        typed_text = st.text_area("Start typing here...")
        end_time = time.time()

        if st.button("Submit"):
            elapsed_time = max(1, end_time - start_time)  # Avoid div by zero
            words = len(typed_text.split())
            wpm = round((words / elapsed_time) * 60, 2)

            # Accuracy
            correct_chars = sum(1 for a, b in zip(sample, typed_text) if a == b)
            accuracy = round((correct_chars / len(sample)) * 100, 2)

            # Show results
            st.subheader("Your Results")
            st.write(f"⏱ Time Taken: {round(elapsed_time, 2)} sec")
            st.write(f"⚡ WPM: {wpm}")
            st.write(f"🎯 Accuracy: {accuracy}%")

            # Save to history
            history[username].append({"wpm": wpm, "accuracy": accuracy})
            save_history(history)

    # Show history graph
    if history[username]:
        st.subheader("📊 Your Progress Over Time")
        wpms = [entry["wpm"] for entry in history[username]]

        fig, ax = plt.subplots()
        ax.plot(range(1, len(wpms) + 1), wpms, marker="o")
        ax.set_xlabel("Attempts")
        ax.set_ylabel("WPM")
        ax.set_title("Typing Speed Progress")
        st.pyplot(fig)

    # Leaderboard
    st.subheader("🏆 Leaderboard")
    scores = []
    for user, records in history.items():
        if records:
            avg_wpm = sum(r["wpm"] for r in records) / len(records)
            scores.append((user, round(avg_wpm, 2)))
    scores.sort(key=lambda x: x[1], reverse=True)
    for i, (user, avg_wpm) in enumerate(scores, 1):
        st.write(f"{i}. **{user}** - {avg_wpm} WPM")
