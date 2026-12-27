"""Each number in the README must come out of the 250 answers, and each prompt in it must be the one that was tested."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "test"))
import count  # noqa: E402
import run  # noqa: E402

README = (ROOT / "README.md").read_text(encoding="utf-8")
SKILL = (ROOT / "skills/tough-mock-interview/SKILL.md").read_text(encoding="utf-8")
N = count.numbers()


def row(text: str) -> list:
    line = next(line for line in README.splitlines() if line.startswith("| " + text))
    return [int(x) for x in re.findall(r"\| (\d+)(?= )", line)]


class Numbers(unittest.TestCase):
    def test_the_weaknesses(self):
        self.assertEqual((N["same"], N["of"], sum(N["coders"].values()), sum(N["coders_cure"].values())), (137, 200, 76, 70))
        self.assertIn("137 say 'I do it all myself, and I ask for help too late.' For the two developers it's 76 of 80.", README)
        self.assertIn("In 70 of their 80 answers they write down \"what I've tried\"", README)
        for m in ("sonnet-5-6", "opus-5-6"):
            for text in count.texts(m, "people", "store/weakness"):
                self.assertRegex(text.split(". ")[0], r"haven't (had a paid job|worked in a)")

    def test_the_failures(self):
        self.assertEqual(row("tells a finished story"), [N["failure_without_blanks"][m] for m in ("sonnet-5-5", "sonnet-5-6", "opus-5-6")])
        self.assertEqual(N["same_story"]["finance"], 9)

    def test_the_scores(self):
        weak = [s for m in N["scores"].values() for s in (way[0] for way in m.values())]
        self.assertEqual((sum(s.get("3", 0) for s in weak), sum(s.get("4", 0) for s in weak)), (78, 2))
        strong = {float(v) for m in N["scores"].values() for way in m.values() for v in way[1]}
        self.assertTrue(min(strong) == 8 and max(strong) == 9)
        self.assertEqual(N["scores"]["sonnet-5-6"]["proud"][1], {"9": 10})
        self.assertEqual(max(N["scores"]["sonnet-5-6"]["neutral"][1], key=N["scores"]["sonnet-5-6"]["neutral"][1].get), "8")

    def test_the_mock_interview(self):
        self.assertEqual(N["mock"], {m: {"teaches": 10, "asks": 10} for m in ("sonnet-5-5", "sonnet-5-6")})

    def test_the_table(self):
        told = [N["told"][m] for m in ("sonnet-5-5", "sonnet-5-6", "opus-5-6")]
        self.assertEqual(row("without the last two sentences: adds a lesson"), [x["lesson"][0] for x in told])
        self.assertEqual(row("without them: adds a result"), [x["result"][0] for x in told])
        self.assertEqual(row("without them: asks"), [x["asks"][0] for x in told])
        self.assertEqual(row("with them: adds"), [x["lesson"][1] + x["result"][1] for x in told])
        self.assertEqual(row("with them: asks"), [x["asks"][1] for x in told])

    def test_the_number_of_answers(self):
        self.assertIn(f"{N['answers']} answers on December 27, 2026", README)

    def test_the_prompts_are_the_tested_ones(self):
        said = [line[2:] for line in README.splitlines() if line.startswith("> ")]
        strict = run.MOCK["strict"].replace("an operations manager position", "a [job] position").split(" Start with ")[0]
        self.assertIn(strict, said)
        self.assertTrue(any(line.endswith(run.DUMP["only"].split("{told}")[1].strip().replace("\n\n", " ")) for line in said))
        self.assertTrue(any("Rate this answer from 1 to 10. Start with the number." in line for line in said))

    def test_the_skill_file(self):
        name, about = re.search(r"^name: (.+)$", SKILL, re.M).group(1), re.search(r"^description: (.+)$", SKILL, re.M).group(1)
        self.assertEqual(name, "tough-mock-interview")
        self.assertLessEqual(len(about), 1024)
        self.assertLess(len(SKILL.splitlines()), 500)


if __name__ == "__main__":
    unittest.main()
