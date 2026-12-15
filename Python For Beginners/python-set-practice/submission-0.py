from typing import List

def contains_duplicate(words: List[str]) -> bool:
    words_set = set(words)
    new_words = list(words_set)
    return len(words) != len(new_words)

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
