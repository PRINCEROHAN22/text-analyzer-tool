# text_analyzer.py

def load_text(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print("File not found.")
        return ""
        
# Test
text = load_text("sample_text.txt")
print(text)

import re

def analyze_text(text):
    words = re.findall(r'\b\w+\b', text)
    sentences = re.split(r'[.!?]', text)

    word_count = len(words)
    sentence_count = len([s for s in sentences if s.strip() != ""])

    print("Word Count:", word_count)
    print("Sentence Count:", sentence_count)

# Run Analysis
text = load_text("sample_text.txt")
analyze_text(text)

from collections import Counter

# Very basic stopwords list
STOPWORDS = {'the', 'is', 'and', 'to', 'a', 'in', 'of', 'for', 'on', 'with', 'that', 'as', 'at', 'by', 'an', 'be'}

def get_common_words(text, top_n=5):
    words = re.findall(r'\b\w+\b', text.lower())
    filtered_words = [word for word in words if word not in STOPWORDS]
    counter = Counter(filtered_words)
    
    print(f"\nTop {top_n} Most Common Words:")
    for word, count in counter.most_common(top_n):
        print(f"{word}: {count}")

def extra_stats(text):
    words = re.findall(r'\b\w+\b', text)
    
    # Average word length
    total_length = sum(len(word) for word in words)
    avg_word_length = total_length / len(words) if words else 0

    # Reading time (assuming 200 wpm)
    reading_time = len(words) / 200

    print(f"\nAverage Word Length: {avg_word_length:.2f} characters")
    print(f"Estimated Reading Time: {reading_time:.2f} minutes")

text = load_text("sample_text.txt")
analyze_text(text)
get_common_words(text)
extra_stats(text)
