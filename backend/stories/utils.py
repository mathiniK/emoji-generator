import random

WORDS_TO_EMOJI = {
    "happy": "😊",
    "sad": "😢",
    "love": "❤️",
    "angry": "😠",
    "surprised": "😲",
    "funny": "😂",
    "cat": "🐱",
    "dog": "🐶",
    "star": "⭐",
    "fire": "🔥",
    "tea": "🍵",
    "coffee": "☕",
    "music": "🎵",
    "party": "🎉",
    "travel": "✈️",
    "food": "🍔",
    "drink": "🍹",
    "sleep": "😴",
    "work": "💼",
    "pizza": "🍕",
    "cake": "🎂",
}

FALLBACK_EMOJIS = ["🌟", "💫", "✨", "🎈", "🎊"]

def generate_emoji_story(text: str) -> str:
    words = text.lower().split()
    emojis = []

    for w in words:
        clean = "".join(ch for ch in w if ch.isalnum())
        if clean in WORDS_TO_EMOJI:
            emojis.append(WORDS_TO_EMOJI[clean])
        else 
            if random.random() < 0.3:

  emojis.append(random.choice(FALLBACK_EMOJIS))

  if not emojis:
      emojis = [random.choice(FALLBACK_EMOJIS) for _ in range(3)]

      return " ".join(emojis)