# Python modules
import pandas as pd # Data handling
import operator # Using operators
from numpy import dot
from numpy.linalg import norm

# Load the file and extract the clean horoscopes
df = pd.read_csv('horoscopes.csv')
texts = df['horoscope-clean'].values

def stopwords():
    """ Stopword list for American English
    """
    return ["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "something", "so", "than", "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"]

def tokenizer(text, lower=True, stopword=True):
    """A tokenizer function to turn the text into a list of all the words rather than one coherent string

    Args:
        text (str): The text to be tokenized
        lower (bool, optional): Whether or not to lowercase all the words. Normalizes the text. Defaults to True.
        stopword (bool, optional): Whether or not to filter stopwords. Filters if true. Defaults to True.

    Returns:
        list: A list of all the words used in the text.
    """
    if stopword:
        stopwordlist = stopwords()
        tokens = [token for token in text.lower().split(' ') if token not in stopwordlist]

    elif lower:
        tokens = text.lower().split()

    else:
        tokens = text.split()

    return tokens

def word_count(text, sort = True, stopword=True):
    """Counts how many times each word is used

    Args:
        text (str): The text in which to count words
        sort (bool, optional): Whether or not to sort the returned wordcounter. Defaults to True.
        stopword (bool, optional): Whether or not to filter stopwords. Defaults to True.

    Returns:
        dict: A dictionary containing the words and how many times they have been used as key-value pairs
    """
    counter = dict()
    for word in tokenizer(text, stopword=stopword): # For each time a word is used, 1 is added to the counter for that word
        counter.setdefault(word, 0)
        counter[word] = counter[word] + 1

    if sort: # The dictionary is sorted if sort is set to True
        counter = dict(sorted(counter.items(), key=operator.itemgetter(1), reverse=True))

    return counter

def intersection(lst1, lst2):
    """Is used to find places in wich the two lists intersect

    Args:
        lst1 (list): the first list
        lst2 (list): the second list

    Returns:
        list: a list of the words appearing in both lists
    """
    return list(set(lst1) & set(lst2))

def difference(lst1, lst2):
    """Is used to find the difference between two lists

    Args:
        lst1 (list): the first list
        lst2 (list): the second list

    Returns:
        list: a list of the words that appear in lst1 but not in lst2
    """
    return list(set(lst1).difference(set(lst2)))

def main():
    # Getting and printing a list of the 100 most common words without stopwords
    wc_filtered = word_count(' '.join(texts))
    wc_items = wc_filtered.items()
    lst2 = list(wc_items)[:100]
    print('[INFO] Word count with stopword filtering:')
    print(lst2)
    print()

    # Getting and printing a list of the 100 most used words with stopwords
    wc_unfiltered = word_count(' '.join(texts),stopword=False)
    wc_items = wc_unfiltered.items()
    lst1 = list(wc_items)[:100]
    print('[INFO] Word count without stopword filtering:')
    print(lst1)
    print()
    
    # Using the intersection() function to print the words that appear in both lists
    print(f"[INFO] These {len(intersection(lst1, lst2))} words appear in both lists:")
    print(intersection(lst1, lst2))
    print()

    # Using the difference() function to find the words appear in one but no the other
    print(f"[INFO] These {len(difference(lst1, lst2))} words appear in the list without stopword filtering, but not in the one with stopword filtering:")
    print(difference(lst1, lst2))
    print()

if __name__ == "__main__":
    main()