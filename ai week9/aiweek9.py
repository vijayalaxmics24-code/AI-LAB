import re
from itertools import combinations


knowledge_base = [
    "~Human(x) | Mortal(x)",
    "Human(Socrates)"
]

query = "Mortal(Socrates)"


def parse_clause(clause):
    return [literal.strip() for literal in clause.split("|")]

def substitute(term, substitution):
    while term in substitution:
        term = substitution[term]
    return term


def apply_substitution(literal, substitution):
    neg = "~" if literal.startswith("~") else ""
    atom = literal[1:] if neg else literal

    match = re.match(r"(\w+)\((.*?)\)", atom)

    if not match:
        return literal

    predicate = match.group(1)
    arguments = match.group(2).split(",")

    arguments = [
        substitute(arg.strip(), substitution)
        for arg in arguments
    ]

    return neg + predicate + "(" + ",".join(arguments) + ")"


def unify(lit1, lit2):
    neg1 = lit1.startswith("~")
    neg2 = lit2.startswith("~")

    if neg1 == neg2:
        return None

    atom1 = lit1[1:] if neg1 else lit1
    atom2 = lit2[1:] if neg2 else lit2

    m1 = re.match(r"(\w+)\((.*?)\)", atom1)
    m2 = re.match(r"(\w+)\((.*?)\)", atom2)

    if not m1 or not m2:
        return None

    if m1.group(1) != m2.group(1):
        return None

    args1 = m1.group(2).split(",")
    args2 = m2.group(2).split(",")

    if len(args1) != len(args2):
        return None

    substitution = {}

    for a, b in zip(args1, args2):
        a = substitute(a.strip(), substitution)
        b = substitute(b.strip(), substitution)

        if a == b:
            continue

        if re.fullmatch(r"[a-z]", a):
            substitution[a] = b
        elif re.fullmatch(r"[a-z]", b):
            substitution[b] = a
        else:
            return None

    return substitution


def resolve(clause1, clause2):
    resolvents = []

    for l1 in clause1:
        for l2 in clause2:

            substitution = unify(l1, l2)

            if substitution is not None:

                new_clause = [
                    apply_substitution(lit, substitution)
                    for lit in clause1 if lit != l1
                ]

                new_clause += [
                    apply_substitution(lit, substitution)
                    for lit in clause2 if lit != l2
                ]

                new_clause = list(set(new_clause))

                if any(
                    ("~" + lit in new_clause) or
                    (lit.startswith("~") and lit[1:] in new_clause)
                    for lit in new_clause
                ):
                    continue

                resolvents.append(new_clause)

    return resolvents


def resolution(kb, query):

    clauses = [parse_clause(c) for c in kb]

    negated_query = "~" + query
    clauses.append([negated_query])

    print("\nInitial Clauses:")
    for clause in clauses:
        print(clause)

    new = []

    while True:

        pairs = list(combinations(clauses, 2))

        for clause1, clause2 in pairs:

            resolvents = resolve(clause1, clause2)

            for resolvent in resolvents:

                if len(resolvent) == 0:
                    print("\nEmpty clause obtained!")
                    print("Contradiction found.")
                    return True

                if resolvent not in clauses and resolvent not in new:
                    new.append(resolvent)

        if not new:
            return False

        clauses.extend(new)
        new = []


print("Knowledge Base:")
for fact in knowledge_base:
    print(fact)

print("\nQuery:", query)

result = resolution(knowledge_base, query)

if result:
    print("\nRESULT: Query is PROVED.")
else:
    print("\nRESULT: Query cannot be proved.")
