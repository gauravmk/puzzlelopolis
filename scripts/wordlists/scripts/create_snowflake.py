# We want examples of sets of 5 words that are 2 4-letter and 3 5-letter. They have the same first 3 letter prefix

# Create map of words by their first 3 letter prefix
word_map = {}

with open("ngrams/5.txt", "r") as file:
  for word in file.readlines():
    prefix = word[:4]
    if prefix not in word_map:
      word_map[prefix] = []
    word_map[prefix].append(word)

for prefix in word_map:
  word_list = word_map[prefix]
  if len(word_list) >= 3:
    print(word_list)
