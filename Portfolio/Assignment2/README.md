# Assignment 2 - Horoscopes and Word Importance

## Group
- Jakob Graabæk Smit

## How to execute
To execute the solution to problem 1:

```
$ python3 problem1.py
```
To execute the solution to problem 2:

```
$ python3 problem2.py
```
To execute the solution to problem 3:

```
$ python3 problem3.py
```

## Problem description
### Problem 1: With or without function words ###

Compare the top 100 most frequent words in all horoscopes with and without stopwords (i.e. function words), what seems to be the most striking differences? You should include your stopword list (or a link to) in the answer. You can use a wordcloud to visualize the comparison (requires that you `pip install wordcloud` from the terminal) 

### Problem 2: Sign-specific indexing ###

Compare top 200 most frequent words for at least three different Zodiac signs (ex. virgo, leo, pisces) using the `difference` set function from Problem 1. Are there any apparent characteristics/distinct differences between the signs?

### Problem 3: Document similarity ###

Generate a document-term matrix from the horoscope data and extract $n$ documents, where $n > 5$. Compute the similarity between all extracted documents and, in natural langauge, explain the extrema (the similarity between the two least and two most similar documents).

## Discussions/results

### Problem 1
Given the results of the scripts, it is clear that a large portion of the horoscopes are stopwords. In fact, only 37 words appear in both the lists with and without stopwords. In addition to this, a large portion of the words marked as stopwords are the ones used many times, such as 'for'(4805 times) and 'but'(6358), while the words that actually appear in both lists are much less commonly used. Therefore, one can conclude that horoscopes mainly consist of stopwords, and it could therefore be argued that horoscopes do not have that much meaning, or weight, to them.

### Problem 2
Running the script shows that only between 19-21 of the 200 most frequent words are not used in the other horosopces. Based on this, the conclusion in this problem is largely the same as in problem 1. Horoscopes not only use mainly stopwords, they also use mainly the same words in different horoscopes. This means that the horoscopes are not very different, and therefore might not be as useful as one might think.