def find_intersection(list1: list, list2: list) -> list:
  resultnt = []
  for x in list1:
    if x in list2:
      resultnt.append(x)
      resultnt.sort()
      # print(resultnt)
  return list(sorted(set(resultnt)))
