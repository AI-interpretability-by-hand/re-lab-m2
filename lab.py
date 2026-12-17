"""M2 · When does a backup head take over?"""


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def M2():
    # M2 · When does a backup head take over?

    def run(dynamic, drop_a=False, drop_b=False, replay=None):
        a = 0 if drop_a else 3
        b = 2 if (not dynamic or a == 0) else 0
        if replay is not None:
            b = replay
        if drop_b:
            b = 0
        gap = a + b if dynamic else min(3, a + b)
        return gap, b

    for dynamic in (False, True):
        scores = [run(dynamic, i, j)[0]
                  for i, j in [(0,0), (1,0), (0,1), (1,1)]]
        clean, no_a, no_b, neither = scores
        interaction = (no_a - neither) - (clean - no_b)
        b0 = run(dynamic)[1]
        frozen = run(dynamic, drop_a=True, replay=b0)[0]
        # TODO repair · See README.md for the exercise.
        repair = todo("repair")
        assert scores == [3, 2, 3, 0]
        assert interaction == 2
        assert repair == (2 if dynamic else 0)
        print(dynamic, scores, interaction, b0, frozen, repair)


if __name__ == "__main__":
    M2()
