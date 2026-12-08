P = lambda name, *args: ("pred", name, args)
Not = lambda a: ("not", a)
And = lambda a, b: ("and", a, b)
Or = lambda a, b: ("or", a, b)
Implies = lambda a, b: ("implies", a, b)
Iff = lambda a, b: ("iff", a, b)
ForAll = lambda v, a: ("forall", v, a)


def pretty(e):
    op = e[0]
    if op == "pred":
        return f"{e[1]}({', '.join(e[2])})"
    if op == "not":
        return f"~{pretty(e[1])}"
    if op in ("and", "or", "implies", "iff"):
        sym = {"and": " ^ ", "or": " v ", "implies": " => ", "iff": " <=> "}[op]
        return f"({pretty(e[1])}{sym}{pretty(e[2])})"
    if op == "forall":
        return f"∀{e[1]} {pretty(e[2])}"

def elim_implications(e):
    op = e[0]
    if op == "iff":
        a, b = elim_implications(e[1]), elim_implications(e[2])
        return And(Or(Not(a), b), Or(Not(b), a))
    if op == "implies":
        return Or(Not(elim_implications(e[1])), elim_implications(e[2]))
    if op in ("and", "or"):
        return (op, elim_implications(e[1]), elim_implications(e[2]))
    if op == "not":
        return Not(elim_implications(e[1]))
    if op == "forall":
        return ForAll(e[1], elim_implications(e[2]))
    return e

def move_not(e):
    op = e[0]
    if op == "not":
        sub = e[1]
        if sub[0] == "not":
            return move_not(sub[1])
        if sub[0] == "and":
            return Or(move_not(Not(sub[1])), move_not(Not(sub[2])))
        if sub[0] == "or":
            return And(move_not(Not(sub[1])), move_not(Not(sub[2])))
        return Not(sub)
    if op in ("and", "or"):
        return (op, move_not(e[1]), move_not(e[2]))
    if op == "forall":
        return ForAll(e[1], move_not(e[2]))
    return e


def drop_forall(e):
    op = e[0]
    if op == "forall":
        return drop_forall(e[2])
    if op in ("and", "or"):
        return (op, drop_forall(e[1]), drop_forall(e[2]))
    if op == "not":
        return Not(drop_forall(e[1]))
    return e

def distribute(e):
    if e[0] == "and":
        return And(distribute(e[1]), distribute(e[2]))
    if e[0] == "or":
        a, b = distribute(e[1]), distribute(e[2])
        if a[0] == "and":
            return And(distribute(Or(a[1], b)), distribute(Or(a[2], b)))
        if b[0] == "and":
            return And(distribute(Or(a, b[1])), distribute(Or(a, b[2])))
        return Or(a, b)
    return e

def get_literals(e):
    if e[0] == "or":
        return get_literals(e[1]) + get_literals(e[2])
    return [pretty(e)]


def get_clauses(e):
    if e[0] == "and":
        return get_clauses(e[1]) + get_clauses(e[2])
    return [" v ".join(get_literals(e))]


def fol_to_cnf(formula):
    print("FOL :", pretty(formula))
    step1 = elim_implications(formula)
    step2 = move_not(step1)
    step3 = drop_forall(step2)
    step4 = distribute(step3)
    clauses = get_clauses(step4)
    print("CNF Clauses:")
    for i, c in enumerate(clauses, 1):
        print(f"  {i}. {c}")
    print("-" * 60)


if __name__ == "__main__":
    f1a = ForAll("x", Implies(
        Implies(P("Employee", "x"), P("Project", "y")),
        And(P("Manager", "z"), P("Supervises", "z", "x"))
    ))

    f1b = ForAll("a", Implies(
        P("Project", "a"),
        Implies(
            And(P("Assigned", "a", "x"), P("Employee", "x")),
            And(P("Manager", "z"), And(P("Allocate", "a", "r"), P("Resource", "r")))
        )
    ))

    f2 = ForAll("x", Iff(
        Implies(P("Student", "x"), P("Eligible", "x")),
        ForAll("y", And(P("Complete", "x", "y"), And(P("Course", "y"), Not(P("DisciplineRecord", "x")))))
    ))

    for formula in (f1a, f1b, f2):
        fol_to_cnf(formula)