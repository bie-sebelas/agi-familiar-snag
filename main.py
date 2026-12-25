"""AGI Hits One Familiar Snag.

Revised from the Antigravity pick of the same title: the vague
"familiar snag" is made concrete and everyday. By 2030 AGI handles
Daniel's job, taxes and love life in 9 minutes daily, yet the one
task it still cannot do for itself is proving it is not a robot,
so it wakes him at 3:04 AM to click the checkbox. The twist is
kept in the final clause, after the superhuman competence.
"""

import os
from pathlib import Path

LINE = (
    "By 2030, AGI will run Daniel's job, taxes and love life in "
    "9 minutes daily, then wake him at 3:04 AM to click "
    "'I am not a robot' for it."
)


def main() -> None:
    # Bounty gate is 1-180 characters; keep the prediction in the
    # 120-170 band, one line, no padding the judge would trim.
    assert 120 <= len(LINE) <= 170, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert "Daniel" in LINE, "the prediction needs its named person"
    assert "9 minutes" in LINE, "the prediction needs its exact number"
    assert "3:04 AM" in LINE, "the prediction needs its exact time"
    assert "2030" in LINE, "the prediction must be about 2030"
    assert LINE.startswith("By 2030, AGI will run"), "open on the AGI claim"
    assert "Daniel's" in LINE, "the snag must stay Daniel's problem"
    # Guard the joke's load-bearing beats so a future edit cannot
    # quietly drop the competence list or the captcha twist.
    assert "job, taxes and love life" in LINE, "keep the competence list"
    assert "wake him at 3:04 AM" in LINE, "keep the rude awakening"
    assert "'I am not a robot' for it" in LINE, "keep the captcha twist"
    # The twist only lands if it stays the final clause, after the
    # competence claim, in that order.
    assert LINE.endswith("'I am not a robot' for it."), "twist must end the line"
    assert (
        LINE.index("job, taxes and love life")
        < LINE.index("wake him at 3:04 AM")
        < LINE.index("'I am not a robot' for it")
    ), "keep competence, awakening, then twist in order"
    assert "  " not in LINE, "LINE must not contain double spaces"
    assert len(LINE) == 136, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
