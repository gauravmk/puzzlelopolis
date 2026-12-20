gram_files = {}
for i in range(4, 11):
    gram_files[i] = open(f'ngrams/{i}_tmp.txt', 'w')


index = 0

with open('raw/google_common_words.txt') as filehandle:
    for row in filehandle:
        index += 1
        if row[0] == '#':
            continue
        if index > 30000:
            break
        word_length = len(row) - 1
        if word_length in gram_files:
            gram_files[word_length].write(row)



exit()
with open('raw/spreadthewordlist.txt') as filehandle:
    for row in filehandle:
        [normalized_word, score] = row.strip().lower().split(";")
        if score != '50':
            continue
        word_length = len(normalized_word)
        if len(normalized_word) in gram_files:
            gram_files[word_length].write(f"{normalized_word}\n")

