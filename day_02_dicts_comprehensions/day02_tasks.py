"""Day 02 tasks - Dicts & Comprehensions. Fill in each TODO, then run:
    python day_02_dicts_comprehensions/day02_tasks.py
"""
from collections import Counter  # used in task 2


def task1_basics():
    d = { "apple":3, "banana":5}
    
    # get the value of apple, mango, get(2 ways), get Or default
    print(f"Value of apple from d : {d['apple']}")
    print(f"Value of apple from d : {d.get('apple')}")

    # print(f"Value of mongo from d : {d['mongo']}") # KeyError: 'apple1'
    print(f"Value of mongo from d : {d.get('mongo')}")

    print(f"Get or default value of graps : {d.get('graps',10)}")

    # check banana is present in d, add new key value set and delete it(2 ways)
    present = "banana" in d
    print(f"Banana is present in dict : {present}")

    # print d["apple"], d.get("mango"), d.get("mango", 0)
    # check "banana" in d, add a key, delete a key

    d['guava']=3
    present_guava = "guava" in d
    print(f"Guava is present in dict : {present_guava}")

    del d['banana']
    print(f"Value of banana in dict : {d.get('banana')}")

    d.pop("guava")
    print(d)
    print("==================================================================")

def task2_word_frequency():
    words = ["java", "python", "java", "api", "python", "java"]
    # (a) count using d.get(w, 0) + 1
    # (b) count using Counter(words)
    # Expected: java=3, python=2, api=1
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    print(counts)

    c = Counter(words)
    print(c)
    print(f"Object matching : {counts == c}")
    print("==================================================================")

def task3_group_by_length():
    words = ["api", "java", "go", "python", "rust"]
    # group by len(word) using setdefault
    # Expected: {3: ["api"], 4: ["java", "rust"], 2: ["go"], 6: ["python"]}
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    print(groups)
    print("==================================================================")

def task4_comprehension():
    words = [" api ", "", "java", "  ", "python"]
    # {word: len(word)} after strip, skip blanks (one comprehension)
    # Expected: {"api": 3, "java": 4, "python": 6}
    # groups = {word.strip() : len(word.strip()) for word in words if word.strip()}
    groups = {s : len(s) for word in words if(s:= word.strip())}
    print(groups)
    print("==================================================================")

def task5_sorted_items():
    counts = {"java": 3, "python": 2, "api": 1}
    # print "key: value" per entry, sorted by count descending
    # hint: sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    items = sorted(counts.items(),key=lambda kv: kv[1], reverse=True)
    for k,v in items:
        print(f"{k}: {v}")
    print("==================================================================")
    


def task6_invert():
    d = {"a": 1, "b": 2}
    # invert using a comprehension
    # Expected: {1: "a", 2: "b"}
    invert = { v:k for k,v in d.items()}
    print(invert)
    print("==================================================================")
    

if __name__ == "__main__":
    for task in (task1_basics, task2_word_frequency, task3_group_by_length,
                 task4_comprehension, task5_sorted_items, task6_invert):
        print(f"--- {task.__name__} ---")
        task()
