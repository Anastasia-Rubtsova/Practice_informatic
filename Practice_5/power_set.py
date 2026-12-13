def power_set(items):
    subsets = [()]
    for item in items:
        new_subsets = []
        for s in subsets:
            new_subsets.append(s + (item,))
        subsets.extend(new_subsets)
    return subsets
