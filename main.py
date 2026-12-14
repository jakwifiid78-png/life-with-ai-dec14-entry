"""One Line, Real Laughs: Life With AI Assistants entry.

Writes one one-liner about daily life with AI assistants (126
characters, under the 140-character gate) to /output/entry.txt.
The comic turn is habit transfer: after prompting assistants all
day, the speaker starts giving people prompt-style instructions,
and his mother answers in the assistant's own refusal voice.
Standard library only, no network access, deterministic output.
"""

import os

ENTRY = (
    "I now talk to people like prompts: 'Be concise, friendly, "
    "no bullet points.' My mother replied, 'As an AI language "
    "model, no.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
