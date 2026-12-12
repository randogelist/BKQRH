"""Check the finite rational inequalities in DISK.md with Python 3.8+.

Each (a, b, r) encloses (a+ib)/S with Euclidean error at most r/S.
Polynomial lists start with the constant coefficient. This script does
not determine the BKQRH residue or check the infinite analytic argument.
"""

from math import factorial, isqrt

S = 10**36
DEGREE = 12
ZERO = (0, 0, 0)
ONE = (S, 0, 0)
BERNOULLI = [(1, 6), (-1, 30), (1, 42), (-1, 30), (5, 66), (-691, 2730)]


def rat(a, b=1):
    """Enclose a/b by rounding down and paying one unit if inexact."""
    return S * a // b, 0, int((S * a) % b != 0)


def plus(x, y):
    a, b, r = x
    c, d, t = y
    return a + c, b + d, r + t


def neg(x):
    a, b, r = x
    return -a, -b, r


def times(x, y):
    a, b, r = x
    c, d, t = y
    error = (isqrt(a*a + b*b) + 1)*t + (isqrt(c*c + d*d) + 1)*r + r*t
    # Round up the propagated error, plus two units for the center.
    return (a*c - b*d) // S, (a*d + b*c) // S, 3 + error // S


def upper(x):
    """Upper bound for S times the modulus."""
    a, b, r = x
    return isqrt(a*a + b*b) + 1 + r


def log_disk(n):
    value = sum(2*S*(n-1)**k // (k*(n+1)**k) for k in range(1, 800, 2))
    return value, 0, 401


def power_at_center(center, log_n):
    """Enclose n^(-center) by a scaled exponential."""
    z = times(times(center, log_n), rat(-1, 64))
    assert upper(z) < S
    value = ONE
    for k in range(36, 0, -1):
        value = plus(ONE, times(times(value, z), rat(1, k)))
    value = plus(value, (0, 0, 1))
    for _ in range(6):
        value = times(value, value)
    return value


def scalar(x):
    return [x] + [ZERO] * DEGREE


def scale(x, poly):
    return [times(x, y) for y in poly]


def add(left, right):
    assert len(left) == len(right)
    return [plus(x, y) for x, y in zip(left, right)]


def multiply(left, right):
    """Polynomial product modulo z^(DEGREE+1)."""
    result = scalar(ZERO)
    for j, x in enumerate(left):
        for k, y in enumerate(right[:DEGREE+1-j]):
            result[j+k] = plus(result[j+k], times(x, y))
    return result


def em_at_center(real_hundredths, logs):
    """Taylor coefficients of M(center + z) in DISK.md."""
    center = (real_hundredths*S // 100, 1415*S // 100, 0)
    a, b, radius = plus(center, rat(-1))
    assert radius == 0
    denominator = a*a + b*b
    inv = (S*S*a // denominator, -S*S*b // denominator, 2)
    geometric = [inv]
    for _ in range(DEGREE):
        geometric.append(times(geometric[-1], neg(inv)))
    bracket = add(scalar(rat(1, 2)), scale(rat(16), geometric))

    rising = scalar(ONE)
    for k in range(11):
        rising = multiply(rising, [plus(center, rat(k)), ONE])
        if k % 2 == 0:
            numerator, denom = BERNOULLI[k // 2]
            coeff = rat(numerator, denom * factorial(k+2) * 16**(k+1))
            bracket = add(bracket, scale(coeff, rising))

    total = scalar(ZERO)
    for n, log_n in enumerate(logs, 1):
        poly = [power_at_center(center, log_n)]
        for k in range(1, DEGREE+1):
            poly.append(times(times(poly[-1], neg(log_n)), rat(1, k)))
        total = add(total, poly if n < 16 else multiply(bracket, poly))
    return total


def table(rows):
    assert len(rows) == 5
    return [(u*S // 10**6, v*S // 10**6, 0) for u, v in rows] + [ZERO]*(DEGREE-4)


def norm_quarter(poly):
    return sum(upper(x) // 4**k + 1 for k, x in enumerate(poly))


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled. Run without -O or PYTHONOPTIMIZE.")
    assert 2*15**801*17**2*S < 801*(17**2-15**2)*17**801
    assert 3*S < factorial(37)
    logs = [log_disk(n) for n in range(1, 17)]
    F = em_at_center(67, logs)
    W = add(F, scale(rat(-1), em_at_center(-33, logs)))
    A = table([(123345, 28618), (688090, 81694), (-271510, -87139),
               (70233, 42412), (-12835, -13508)])
    J = table([(1044326, 228622), (-813382, -375688), (304401, 251085),
               (-67997, -101331), (8093, 28633)])
    P = table([(118433, 1476), (741751, -40401), (310168, 55126),
               (75804, 23559), (13587, 5151)])

    for label, src, approx in [("F", F, A), ("W", W, J)]:
        error = max(upper(plus(x, neg(y))) for x, y in zip(src[:5], approx[:5]))
        tail = max(upper(x) for x in src[5:])
        assert 10**6 * error < 2*S
        assert 1000 * tail < 8*S
        print(label, "coefficient error (0..4) <=", error*10**9 // S + 1, "billionths")
        print(label, "coefficient modulus (5..12) <=", tail*10**6 // S + 1, "millionths")

    residual = add(A, scale(rat(-1), multiply(P, J)))
    assert 10**6 * norm_quarter(residual) < 5*S
    assert 1000 * norm_quarter(P) < 326*S
    assert 1000 * norm_quarter([ZERO] + J[1:]) < 251*S
    powers = [ONE]
    for _ in range(4):
        powers.append(times(powers[-1], rat(22, 100)))
    derivative = upper(plus(P[1], rat(-3, 4)))
    derivative += sum(k * upper(times(powers[k-1], P[k])) for k in range(2, 5))
    nonlinear = sum(upper(times(powers[k], P[k])) for k in range(2, 5))
    assert derivative * 1000 < 193*S
    assert nonlinear * 1000 < 17*S
    assert all(upper(plus(P[0], rat(-j, 4))) * 1000 < 132*S for j in (0, 1))
    assert P[1][0] > 741*S // 1000
    distance = upper(plus(times(P[1], rat(17, 100)), neg(P[0])))
    assert distance * 1000 < 16*P[1][0]
    print("All finite coefficient and polynomial bounds in DISK.md passed.")


if __name__ == "__main__":
    main()
