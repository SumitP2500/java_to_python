print("===================================================================")
# Task: Given words = ["  api ", "", " java", "  ", "python "], iterate directly over each item, strip it, skip blanks, and collect unique non-blank words into a list.
# Java mental model: for (String w : words)
words = ["  api ", "", " java", "  ", "python "]
unique_words = []
for word in words:
    stripped_word = word.strip()
    if stripped_word is not None and stripped_word != "" and stripped_word not in unique_words:
        unique_words.append(stripped_word)
print(f"Unique words: {unique_words}")
print("===================================================================")
# for_counter_demo.py (for with index/range)

# Task: Use range(len(items)) (or enumerate(items)) to print 0: first, 1: second, etc., and also test a step loop range(0, 10, 2).

# Java mental model: for (int i = 0; i < n; i++)
items = ["first", "second", "third", "fourth"]
for i in range(len(items)):
    print(f"{i}: {items[i]}")

for i in range(0,10,2):
    print(f"Step loop: {i}")

print(f"range(10): {list(range(10))}")
print(f"range(5,10): {list(range(5,10))}")
print(f"range(0,10,2): {list(range(0,10,2))}")

print("===================================================================")
# Task: Pop items from a copy of a queue/list until empty (or until a max_steps guard triggers), counting how many items were processed.

# Java mental model: while (!queue.isEmpty() && steps < maxSteps)
list_items = ["first", "second", "third", "fourth"]
max_items = len(list_items)
i = 0
while list_items and i < max_items:
    item = list_items.pop(0)
    i += 1
    print(f"Processing item: {item}")
print(f"Total items processed: {i}")
print("===================================================================")