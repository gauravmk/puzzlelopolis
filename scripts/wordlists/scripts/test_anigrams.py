import time
import json
import sys
from difflib import SequenceMatcher
from collections import deque

start_words = [[sys.argv[1]]]
banned_words = ["trigeminal", "germain", "megan", "patterson"]

with open("test.txt", "w") as fh: 
  fh.truncate(0)

#with open("ngrams/4.txt") as f:
#    for word in f.readlines():
#        start_words.append([word.strip()])


def run():
    with open("adjacency/anigram.json", "r") as file:
        graph = json.load(file)

    stack = deque(start_words) 
   
    while stack:
        m = stack.pop()
        item = m[-1]
        if len(item) == 10:
            add_answer(m)
            continue
        for neighbor in graph[item]:
            if lcs_length(neighbor, item) < len(item)  and not has_shared_suffix(neighbor, item) and neighbor not in banned_words:
                stack.append(m + [neighbor])
        


def add_answer(a):
    print(" -> ".join(a))
    with open("test.txt", "a") as fh:
        fh.write(" -> ".join(a))
        fh.write("\n")


def lcs_length(s1, s2):
    # autojunk=False prevents difflib from ignoring frequent characters in long strings
    matcher = SequenceMatcher(None, s1, s2, autojunk=False)
    match = matcher.find_longest_match(0, len(s1), 0, len(s2))
    return match.size

def has_shared_suffix(s1, s2):
    for suffix in ["ing", "s", "ed"]:
        if s1.endswith(suffix) and s2.endswith(suffix):
            return True
    return False


if __name__ == "__main__":
    run()
