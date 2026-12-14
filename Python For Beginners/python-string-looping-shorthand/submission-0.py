def print_string_characters(word1: str, word2: str) -> None:
    word1len = len(word1)

    for i in range(word1len):
        print(word1[i])
    word2len = len(word2)
    for j in range(word2len):
        print(word2[j])




# do not modify below this line
print_string_characters("Hello, World!", "Good Job!")
