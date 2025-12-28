#!/usr/bin/env python3
"""
Script to compute Type-Token Ratio (TTR) for a given text file.

TTR is calculated as: TTR = number of types / number of tokens
- Types: number of unique word forms
- Tokens: total number of words

The script handles:
1. Lowercasing the first word of each sentence
2. Handling new line symbols
3. Only counting words composed of extended Latin alphabet characters
4. Supports French words with accents and special characters
"""

import re
import string

def preprocess_text(text: str) -> str:
    """
    Preprocess the text to handle sentence start lowercase and new lines.

    Args:
        text: Raw input text

    Returns:
        Preprocessed text
    """
    # Replace new lines with spaces
    text = text.replace('\n', ' ')
    text = text.replace('\r', ' ')

    # Lowercase the first word of each sentence
    # Pattern: [.!?] followed by space and uppercase letter
    #def lowercase_sentence_start(match):
    #    return match.group(1) + ' ' + match.group(2).lower()

    # Handle sentence endings followed by space and uppercase letter
    #text = re.sub(r'([.!?])\s+([A-Z])', lowercase_sentence_start, text)

    # Handle the very first word of the text
    #if text and text[0].isupper():
    #    text = text[0].lower() + text[1:]

    return text

def extract_latin_words(text: str) -> list:
    """
    Extract words composed only of Latin alphabet characters from text.
    Supports extended Latin characters including French accents.

    Args:
        text: Preprocessed text

    Returns:
        List of Latin words
    """
    # Split text into words using whitespace or hyphen as boundary
    words = re.split(r'[\s-]+', text)

    # Extended Latin alphabet including French accents and special characters
    extended_latin_chars = (
        string.ascii_letters +  # Basic English letters
        'ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõöøùúûüýþÿ\''  # Extended Latin
    )

    # Filter words that contain only Latin alphabet characters
    latin_words = []
    for word in words:
        # Remove punctuation from start and end of word
        cleaned_word = word.strip(string.punctuation)

        # Check if cleaned word contains only extended Latin alphabet characters
        if cleaned_word and all(c in extended_latin_chars for c in cleaned_word):
            latin_words.append(cleaned_word.lower())  # Lowercase for consistent counting

    return latin_words

def compute_ttr(words: list) -> tuple:
    """
    Compute TTR and number of types.

    Args:
        words: List of words

    Returns:
        Tuple of (ttr, num_types, num_tokens)
    """
    num_tokens = len(words)
    num_types = len(set(words))

    if num_tokens == 0:
        ttr = 0.0
    else:
        ttr = num_types / num_tokens

    return ttr, num_types, num_tokens

def main():
    # Read input file
    input_file = 'L\'etranger.txt'

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            raw_text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Preprocess text
    preprocessed_text = preprocess_text(raw_text)
    # from nltk.tokenize import word_tokenize
    # Extract Latin words
    #latin_words = word_tokenize(preprocessed_text, language='french')
    latin_words = extract_latin_words(preprocessed_text)
    open("latin_words.txt", "w", encoding="utf-8").write("\n".join(latin_words))

    if not latin_words:
        print("No Latin words found in the text.")
        return

    # Compute TTR
    ttr, num_types, num_tokens = compute_ttr(latin_words)

    # Generate report
    report = f"Type-Token Ratio (TTR) Report\n"
    report += "=" * 30 + "\n"
    report += f"Total number of tokens: {num_tokens}\n"
    report += f"Total number of types: {num_types}\n"
    report += f"TTR: {ttr:.4f}\n"
    report += "=" * 30 + "\n"
    print(report)
    # Save report to file


if __name__ == "__main__":
    main()