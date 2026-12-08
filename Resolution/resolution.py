from itertools import combinations


def is_negated(literal: str) -> bool:
    return literal.startswith("~")


def negate(literal: str) -> str:
    return literal[1:] if is_negated(literal) else f"~{literal}"


def format_clause(clause: frozenset) -> str:
    if not clause:
        return
    return " v ".join(sorted(clause))


def resolve(ci: frozenset, cj: frozenset) -> list[frozenset]:
    resolvents = []
    for lit in ci:
        comp = negate(lit)
        if comp in cj:
            new_clause = (ci - {lit}) | (cj - {comp})
            if any(negate(x) in new_clause for x in new_clause):
                continue
            resolvents.append(frozenset(new_clause))
    return resolvents


def resolution_refutation(kb_clauses: list[set[str]], goal: str) -> bool:
    clauses = [frozenset(c) for c in kb_clauses]
    negated_goal = frozenset({negate(goal)})
    clauses.append(negated_goal)

    print("Initial Clauses in KB (with Negated Goal):")
    for idx, c in enumerate(clauses, 1):
        print(f"  C{idx}: {format_clause(c)}")
    print("-" * 60)

    known = set(clauses)
    step = 1

    while True:
        new_resolvents = []
        for ci, cj in combinations(clauses, 2):
            for resolvent in resolve(ci, cj):
                if resolvent not in known:
                    print(
                        f"Step {step}: Resolve [{format_clause(ci)}] "
                        f"and [{format_clause(cj)}]\n"
                        f"        => {format_clause(resolvent)}"
                    )
                    step += 1

                    if len(resolvent) == 0:
                        print("-" * 60)
                        print(f"Contradiction reached! Therefore, KB |= {goal}")
                        return True

                    known.add(resolvent)
                    new_resolvents.append(resolvent)

        if not new_resolvents:
            print("-" * 60)
            print(f"No new clauses can be derived. Cannot prove {goal}.")
            return False

        clauses.extend(new_resolvents)


if __name__ == "__main__":
    knowledge_base = [
        {"~Valid(Username)", "~Valid(Password)", "Success(Auth)"},
        {"~Success(Auth)", "~Verified(OTP)", "Grant(Access)"},
        {"~Grant(Access)", "Perform(Transaction)"},
        {"Valid(Username)"},
        {"Valid(Password)"},
        {"Verified(OTP)"},
    ]

    query = "Perform(Transaction)"
    resolution_refutation(knowledge_base, query)