
from itertools import product


def implies(p, q):
    return (not p) or q

def iff(p, q):
    return p == q

def tf(value):
    return "T" if value else "F"


def truth_table():
    print("\nTRUTH TABLE")
    print("P  Q  P AND Q  P OR Q  P -> Q  P <-> Q  NOT P")
    print("-" * 47)

    for p, q in product((False, True), repeat=2):
        print(f"{tf(p):<2} {tf(q):<2} {tf(p and q):<8} "
              f"{tf(p or q):<7} {tf(implies(p, q)):<7} "
              f"{tf(iff(p, q)):<8} {tf(not p)}")


def entails(kb, query, symbols):
    counterexamples = []

    for values in product((False, True), repeat=len(symbols)):
        model = dict(zip(symbols, values))

        if all(sentence(model) for sentence in kb):
            if not query(model):
                counterexamples.append(model)

    return len(counterexamples) == 0, counterexamples


def check_example(title, meanings, kb, query):
    symbols = ["P", "Q", "R"]

    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    for symbol, meaning in meanings.items():
        print(f"{symbol}: {meaning}")

    print("\nKnowledge Base:")
    print("1. P -> Q")
    print("2. Q -> R")
    print("3. P")
    print("Query: R")

    result, counterexamples = entails(kb, query, symbols)

    if result:
        print("\nResult: KB entails R.")
        print("The query is TRUE in every model satisfying the KB.")
    else:
        print("\nResult: KB does NOT entail R.")
        print("Counterexample models:")
        for model in counterexamples:
            print({key: tf(value) for key, value in model.items()})


if __name__ == "__main__":

    truth_table()


    rain_kb = [
        lambda m: implies(m["P"], m["Q"]),
        lambda m: implies(m["Q"], m["R"]),
        lambda m: m["P"],
    ]

    check_example(
        "EXAMPLE 1: RAINY ROAD AND ACCIDENT",
        {
            "P": "It is rainy",
            "Q": "Road is wet",
            "R": "Accident may happen"
        },
        rain_kb,
        lambda m: m["R"]
    )

    student_kb = [
        lambda m: implies(m["P"], m["Q"]),
        lambda m: implies(m["Q"], m["R"]),
        lambda m: m["P"],
    ]

    check_example(
        "EXAMPLE 2: STUDENT AND DEGREE",
        {
            "P": "Student studies",
            "Q": "Student passes the exam",
            "R": "Student gets the degree"
        },
        student_kb,
        lambda m: m["R"]
    )
