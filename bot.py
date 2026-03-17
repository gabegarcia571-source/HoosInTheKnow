import os
import json
import requests
from datetime import datetime

STOP_AFTER = datetime(2026, 5, 10)  # Last post date

ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
GROUPME_BOT_ID = os.environ["GROUPME_BOT_ID"]

FOCUS_ROTATION = ["free food", "sports and watch parties", "club and social events", "arts and culture events"]

GABRIEL_EXAMPLES = """
- "Hey everyone, hope your semesters off to a good start. I'm running a pickup basketball program - January 27th - Slaughter - 7pm"
- "Good Morning, Ahead of the snowstorm I want to share a few tips/resources"
- "Evening gents, the powers above asked me to pass along a message."
- "Hey guys, no updates on my end - stay safe. Whoever's bumping Dylan gossett - great taste"
- "Hope everyone's sundays going well. Please make sure to fill out that evaluation ASAP!"
- "Reminder to come play Basketball on tuesday night. I'm thinking slaughter so we can climb or racquetball if you don't want to hoop"
"""

def get_focus_for_week():
    week_number = datetime.now().isocalendar()[1]
    return FOCUS_ROTATION[week_number % len(FOCUS_ROTATION)]

def generate_message(focus: str) -> str:
    today = datetime.now().strftime("%A, %B %d, %Y")

    prompt = f"""Today is {today}. I'm Gabriel, an RA at UVA managing a dorm hall GroupMe called The Hangar.

Search for real events happening at UVA this week. Check:
- studentaffairs.virginia.edu/events
- virginia.edu/calendar  
- hoosinvolved.virginia.edu
- arts.virginia.edu/calendar

This week focus on: {focus}

Write a GroupMe check-in message in my voice. Here's how I actually text my hall:
{GABRIEL_EXAMPLES}

My style: friendly and clear, short sentences, not over-excited, feels like a real person not a bot. Lowercase when casual. Direct. Not performative.

Under 100 words. 3-5 bullets. Light emoji where natural. Write ONLY the final message, nothing else."""

    response = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "anthropic-beta": "interleaved-thinking-2025-05-14",
            "content-type": "application/json",
        },
        json={
            "model": "claude-sonnet-4-20250514",
            "max_tokens": 1000,
            "tools": [{"type": "web_search_20250305", "name": "web_search"}],
            "messages": [{"role": "user", "content": prompt}],
        },
    )

    data = response.json()
    for block in data.get("content", []):
        if block.get("type") == "text":
            return block["text"].strip()

    raise ValueError(f"No text in response: {data}")

def post_to_groupme(message: str):
    response = requests.post(
        "https://api.groupme.com/v3/bots/post",
        json={"bot_id": GROUPME_BOT_ID, "text": message},
    )
    response.raise_for_status()
    print(f"Posted to GroupMe: {response.status_code}")

def main():
    if datetime.now() > STOP_AFTER:
        print(f"Past stop date ({STOP_AFTER.strftime('%B %d, %Y')}). Exiting.")
        return

    focus = get_focus_for_week()
    print(f"This week's focus: {focus}")

    message = generate_message(focus)
    print(f"Generated message:\n{message}\n")

    post_to_groupme(message)
    print("Done.")

if __name__ == "__main__":
    main()
