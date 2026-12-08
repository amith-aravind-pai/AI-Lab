def is_var(x):
    return isinstance(x, str) and x[0].islower()


def occurs_check(var, x, theta):
    if var == x:
        return True
    if is_var(x) and x in theta:
        return occurs_check(var, theta[x], theta)
    if isinstance(x, tuple):
        return any(occurs_check(var, arg, theta) for arg in x[1:])
    return False


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if is_var(x) and x in theta:
        return unify(var, theta[x], theta)
    if occurs_check(var, x, theta):
        return None
    theta[var] = x
    return theta


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if x == y:
        return theta
    if is_var(x):
        return unify_var(x, y, theta)
    if is_var(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


if __name__ == "__main__":
    cases = [
        (("Knows", "x", "y"), ("Knows", "Ram", "Sita")),
        (("P", ("f", "x"), "y"), ("P", ("f", "Ram"), "Sita")),
        (("P", "x", "x"), ("P", "Ram", "y")),
        (("P", ("f", "x"), ("g", "y")), ("P", ("f", "Ram"), ("g", "Sita"))),
        (("P", "x"), ("P", ("f", "x"))),
    ]

    for i, (e1, e2) in enumerate(cases, 1):
        mgu = unify(e1, e2)
        print(f"{i}) {mgu if mgu is not None else 'Not unifiable'}")