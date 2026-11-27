def common_topics(first, second):
    common_set = set(first) & set(second)
    return sorted(common_set)
def all_topics(first, second):
    all_set = set(first) | set(second)
    return sorted(all_set)