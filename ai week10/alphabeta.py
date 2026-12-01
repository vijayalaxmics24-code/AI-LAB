
def alpha_beta(node, alpha, beta, maximizing):

    if not isinstance(node, list):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                print(f"Beta cutoff (alpha={alpha} >= beta={beta})")
                print("Pruned:", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)

            if alpha >= beta:
                print(f"Alpha cutoff (beta={beta} <= alpha={alpha})")
                print("Pruned:", node[i+1:])
                break

        return value


tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

result = alpha_beta(tree, float('-inf'), float('inf'), True)

print("Optimal value:", result)
