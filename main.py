import os


ENTRY_TEXT = """Hey. I heard about the trade, and before anything else — that hollow feeling in your stomach is normal. I have sat exactly where you are, refreshing a number that used to be bigger, doing the maths as if it might change.

Here is what I wish someone had told me then: the money is gone, but the lesson is only expensive if you refuse it. Never put in money you need to sleep. Decide your exit before you enter, and write down why you bought it, so future you can check past you instead of trusting a stranger's certainty.

You are not stupid. You are early in a lesson most people never admit learning. Step away from the charts. Breathe. When you are ready, start small and start honest. I am here."""

def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 700
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
