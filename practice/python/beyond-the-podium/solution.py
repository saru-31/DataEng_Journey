def nth_ranked_player(n: int, data: dict[str, int]) -> str | None:
  if not 1 <= n <= len(data):
    return None

  ranked = sorted(data, key=lambda name: (-data[name], name))
  return ranked[n - 1]
