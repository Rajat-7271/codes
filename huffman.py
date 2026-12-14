import heapq

def huffman(chars, freq):
    heap = []
    count = 0

    # Insert characters into priority queue
    for ch, f in zip(chars, freq):
        heapq.heappush(heap, (f, count, ch))
        count += 1

    # Build Huffman tree
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)

        node = (left, right)
        heapq.heappush(heap, (f1 + f2, count, node))
        count += 1

    # Generate Huffman codes
    def print_codes(node, code=""):
        if isinstance(node, str):
            print(node + ": " + (code or "0"))
            return

        left, right = node
        print_codes(left, code + "0")
        print_codes(right, code + "1")

    if heap:
        print_codes(heap[0][2])


# Main program
n = int(input("Enter number of characters: "))

chars = []
freq = []

for i in range(n):
    ch, f = input("Enter character and frequency: ").split()
    chars.append(ch)
    freq.append(int(f))

huffman(chars, freq)
