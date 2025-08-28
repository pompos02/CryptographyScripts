BITS = 16
BIT_INDICES = range(BITS)

def create_cmxor_sum_expression(ic):
    c = [False] * BITS
    m = [False] * BITS
    c[ic] = True
    m[(BITS - 6 + ic) % BITS] = True
    m[(BITS - 10 + ic) % BITS] = True
    return {"no": ic, "c": c, "m": m}

def replace_cmxor_sum_expression(expression, i, r):
    if i != expression["no"] and expression["m"][i]:
        expression["m"][i] = False
        expression["c"] = [expression["c"][x] ^ r["c"][x] for x in BIT_INDICES]
        expression["m"] = [expression["m"][x] ^ r["m"][x] for x in BIT_INDICES]

def cmxor_sum_expression_to_string(expression):
    c_str = ''.join([f"+c{x}" if expression["c"][x] else "" for x in BIT_INDICES])[1:]
    m_str = ''.join([f"+m{x}" if expression["m"][x] else "" for x in BIT_INDICES])
    return f"m{expression['no']} = {c_str} {m_str}"

def main():
    cm_sum_expressions = [create_cmxor_sum_expression(x) for x in BIT_INDICES]

    for e in cm_sum_expressions:
        print(f"{cmxor_sum_expression_to_string(e)}")

    changed = True
    round = 0
    while changed:
        changed = False

        print()
        print(f"round {round + 1}")
        for i in BIT_INDICES:
            for j in BIT_INDICES:
                s_before = cmxor_sum_expression_to_string(cm_sum_expressions[j])
                replace_cmxor_sum_expression(cm_sum_expressions[j], i, cm_sum_expressions[i])
                s_after = cmxor_sum_expression_to_string(cm_sum_expressions[j])

                if s_before != s_after:
                    print(f"before i={i} j={j} cm[j]: {s_before}")
                    print(f"after  i={i} j={j} cm[j]: {s_after}")
                    print()
                    changed = True
        round += 1

    for e in cm_sum_expressions:
        print(f"{cmxor_sum_expression_to_string(e)}")
        
if __name__ == "__main__":
    main()
