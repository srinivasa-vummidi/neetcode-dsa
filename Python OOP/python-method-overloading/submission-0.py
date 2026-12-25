class TextProcessor:
    # Implement method overloading for format_text method
    
    def format_text(sef,word1, word2 = None):
        if word2 == None:
            return f"{word1.upper()}"
        
        return f"{word1}{word2}"



# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
