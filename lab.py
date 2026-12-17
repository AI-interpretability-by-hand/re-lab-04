"""04 · Reading next-token predictions at intermediate layers"""
import json


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def lab04(rng):
    """Calibrate an affine decoder on three points and test across a ReLU."""
    def final(x, y):
        return x-y-2*max(x-1, 0)
    # TODO a · See README.md for the exercise.
    a = todo("a")
    b = final(1, 1)-final(1, 0)
    c = final(1, 0)-a
    test = [dict(raw=x-y, fitted=a*x+b*y+c, final=final(x, y))
            for x, y in [(1.5, 1), (.5, 1)]]
    return dict(coefficients=[a, b, c], test=test)


if __name__ == "__main__":
    result = lab04(None)
    print(json.dumps(result, indent=2, allow_nan=False))
