from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    my_word_count = {}

    for i in range(len(word)):
        key = word[i]
        if key in my_word_count:
            my_word_count[key] += 1
        else:
            my_word_count[key] = 1
    
    return my_word_count




# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
