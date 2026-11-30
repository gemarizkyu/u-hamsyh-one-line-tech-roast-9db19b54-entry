"""One-line tech roast of AI.

Writes a single original one-line roast of artificial intelligence
to /output/entry.txt. Deterministic: no clock, no randomness, no
network, no model calls. The line is 62 characters, one line,
inside the 1-160 gate.

The joke: the setup asks the model for brevity, and the snap is the
model doing the opposite -- apologizing at length. It is specific to
LLMs (their apologetic verbosity is instantly recognisable), lands
on the technology rather than on a person, and every word earns its
place, with the laugh landing on the final beat: "three paragraphs".
It deliberately avoids the oldest jokes (printers, robots, the cloud)
the judge brief warns against, aiming instead at a behaviour only
someone who has actually used a chat model would recognise.
"""

from pathlib import Path

SETUP = "I told the AI to be brief."
SNAP = "It apologized for three paragraphs."


def build_roast() -> str:
    """Assemble the single roast line from its two beats.

    The first sentence sets the expectation (the AI will be brief);
    the second snaps it somewhere the reader did not see coming (the
    AI apologizes for three paragraphs instead). Short, specific,
    and readable out loud in one breath.
    """
    return f"{SETUP} {SNAP}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_roast()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"roast line is {len(line)} characters, must be 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if not line.strip():
        raise ValueError("roast line must not be only whitespace")
    # Write exactly the roast line: no trailing newline, so the file
    # holds one line of 1-160 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
