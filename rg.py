import collections
import os
import urllib.request
import sys

DICT_URL = "https://raw.githubusercontent.com/danakt/russian-words/master/russian.txt"
DICT_FILENAME = "russian_dictionary.txt"

if sys.version_info[0] < 3:
    input = raw_input

def download_dictionary():
    if not os.path.exists(DICT_FILENAME):
        print("скачивание")
        try:
            urllib.request.urlretrieve(DICT_URL, DICT_FILENAME)
        except Exception as e:
            print("ошибка в скачивании" + str(e))
            return False
    return True

def find_anagrams(user_letters, word_list):
    user_counter = collections.Counter(user_letters.lower())
    found_words = []
    for word in word_list:
        if len(word) < 3: continue
        
        if collections.Counter(word) <= user_counter:
            found_words.append(word)
    return found_words


if download_dictionary():
    
    all_words = []
    try:
        with open(DICT_FILENAME, 'r', encoding='utf-8') as f:
            for line in f:
                w = line.strip().lower()
                if w: all_words.append(w)
    except:
        with open(DICT_FILENAME, 'r', encoding='cp1251') as f:
            for line in f:
                w = line.strip().lower()
                if w: all_words.append(w)

    print("всего слов: " + str(len(all_words)))

    while True:
        letters = input("буквы или стоп ").strip()
        
        if letters == 'стоп' or letters == '':
            break
        results = find_anagrams(letters, all_words)

        results.sort(key=lambda w: (-len(w), w))
        
        if results:
            print("найдено: " + str(len(results)))
            print(", ".join(results[:15]))
        else:
            print("ничего не найдено")

else:
    print("не скачан словарь")