def find_intersection(list1: list, list2: list) -> list:
  return list(sorted(set(list1) & set(list2)))
