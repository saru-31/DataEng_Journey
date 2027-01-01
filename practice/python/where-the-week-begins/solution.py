def is_rotation(pattern, other):
  if pattern != None and other != None:
    if len(pattern) == len(other) and other in (pattern + pattern):
      return bool(1)

  return bool(0)
