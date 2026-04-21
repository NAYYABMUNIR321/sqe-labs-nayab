def count_vowels(text: str) -> int:
    if text is None: raise TypeError("Input cannot be None")
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

def reverse_string(text: str) -> str:
    if text is None: raise TypeError("Input cannot be None")
    return text[::-1] # Ye shortcut hai string reverse karne ka

def is_palindrome(text: str) -> bool:
    if text is None: raise TypeError("Input cannot be None")
    cleaned = "".join(text.split()).lower() # Spaces hatata hai aur lowercase karta hai
    return cleaned == cleaned[::-1]

def word_count(text: str) -> int:
    if text is None: raise TypeError("Input cannot be None")
    return len(text.split())

def capitalise_words(text: str) -> str:
    if text is None: raise TypeError("Input cannot be None")
    return text.title()

def remove_duplicates(text: str) -> str:
    if text is None: raise TypeError("Input cannot be None")
    if not text: return ""
    result = [text[0]]
    for i in range(1, len(text)):
        if text[i] != text[i-1]: # Sirf tab add karega agar pichla character different ho
            result.append(text[i])
    return "".join(result)