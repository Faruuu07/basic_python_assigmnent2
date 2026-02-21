#Q19 - TEXT ANALYSIS

def count_words(text):
    return len(text.split())

def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

def count_consonants(text):
    count = 0
    for ch in text.lower():
        if ch.isalpha() and ch not in "aeiou":
            count += 1
    return count

def reverse_text(text):
    return text[::-1]

def is_palindrome(text):
    return text.lower() == text[::-1].lower()

def remove_vowels(text):
    result = ""
    for ch in text:
        if ch.lower() not in "aeiou":
            result += ch
    return result

def word_frequency(text):
    words = text.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

def longest_word(text):
    words = text.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


print("\n===== Q19: TEXT ANALYSIS =====")

text = input("Enter text: ")

print("Words:", count_words(text))
print("Vowels:", count_vowels(text))
print("Consonants:", count_consonants(text))
print("Reversed:", reverse_text(text))
print("Palindrome:", is_palindrome(text))
print("Without vowels:", remove_vowels(text))
print("Word Frequency:", word_frequency(text))
print("Longest word:", longest_word(text))