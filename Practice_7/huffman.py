import heapq
from collections import Counter


def huffman_codes(text):
    if not text:
        return {}
    counts = Counter(text)
    if len(counts) == 1:
        ch = next(iter(counts))
        return {ch: "0"}

    heap = []
    uid = 0
    for ch, freq in counts.items():
        heapq.heappush(heap, (freq, uid, ch))
        uid += 1

    while len(heap) > 1:
        f1, _, n1 = heapq.heappop(heap)
        f2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, uid, (n1, n2)))
        uid += 1

    _, _, root = heap[0]
    codes = {}

    def walk(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix
            return
        left, right = node
        walk(left, prefix + "0")
        walk(right, prefix + "1")

    walk(root, "")
    return codes
