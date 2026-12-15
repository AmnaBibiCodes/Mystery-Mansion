"""Pure Python checks (no 3D window). Run with: python tests/test_cases.py"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game import cases, config
from game.layouts import LAYOUTS


def main():
    for case in cases.CASES:
        layout = LAYOUTS[case["room"]]
        ids = {o["id"] for o in layout["objects"]}
        assert case["culprit"] in [s["name"] for s in case["suspects"]], case["id"]
        for s in case["suspects"]:
            assert set(s["traits"]) == set(case["trait_text"]), (case["id"], s["name"])
        for c in case["changes"]:
            assert c["obj"] in ids, (case["id"], c["obj"])
            if c["reveals"]:
                trait, value = c["reveals"]
                assert value in case["trait_text"][trait]
        # the culprit must match every clue, and every clue must rule someone out
        culprit = next(s for s in case["suspects"] if s["name"] == case["culprit"])
        for c in case["changes"]:
            if c["reveals"]:
                assert culprit["traits"][c["reveals"][0]] == c["reveals"][1], (case["id"], c["obj"])
        clue_changes = [c for c in case["changes"] if c["reveals"]]
        assert cases.solvable(case, clue_changes), case["id"]
        # count how many 4-change combos are solvable (variety per case)
        combos = [cb for cb in itertools.combinations(case["changes"], config.CHANGES_PER_ROUND)
                  if cases.solvable(case, list(cb))
                  and sum(1 for c in cb if c["reveals"]) >= config.MIN_CLUE_CHANGES]
        assert combos, case["id"]
        for _ in range(50):
            r = cases.make_round(case)
            assert cases.solvable(case, r["changes"])
        print(f"{case['id']:<9} OK  room={case['room']:<8} solvable round variants: {len(combos)}")
    print("All cases valid.")


if __name__ == "__main__":
    main()
