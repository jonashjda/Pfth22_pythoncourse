# Solutions to Assignment 1 - Pattern Generation, Authorization Test, and Sequence Generation
## Group
- Frederik Emil Holst
- Søren Folke Meyer
- Jakob Graabæk Smit


## How to execute
To execute the solution to problem 1:

```
$ python3 Task1.py
```
To execute the solution to problem 2:

```
$ python3 Task2.py
```
To execute the solution to problem 3:

```
$ python3 Task3.py
```

## Problem description
### 1. Binary classification ###

Train a binary (two-label) Naive Bayes classifier that predicts two classes (e.g., `virgo` and `pisces`) of the `sign` variable from the horosope content of `horoscope`. Knowing that the baseline (Zero Rate) accuracy is approximately 50%, discuss the performance (accuracy and confusion matrix) of your classifier. 

### 2. Effects of preprocessing ###

Preprocessing your natural language data before training a classifier can improve performance considerably, Look at the documentation for the `CountVectorizer()` function and use some of the parameters to preprocess your horoscope data. Then train two binary classifier and discuss one with and one without preprocessing and compare the performance.


### 3. Multilabel Classification ###

Train a multilabel Naive Bayes classifier that predicts all twelve classes of the `sign` variable from the horosope content of `horoscope`. Knowing that the baseline (Zero Rate) accuracy is 8.4%, discuss the performance (accuracy and confusion matrix) of your classifier. 

## Conclusions/discussions
### Task 1
When you run the script, this is printed:
```
[INFO] Relative accuracy: 0.5138888888888888
[INFO] Accuracy in instances: 222
```
Given that the zero rate is 50% the classifier is in this case not very good, as the accuracy is only slighter higher than the zero rate. This could mean that horoscopes cannot be accurately classified based on their content, or at least that a Naive Bayes might not be the right tool for such a task.

### Task 2
When running the script, the following is printed
```
[INFO] Relative accuracy: 0.5555555555555556
[INFO] Accuracy in instances: 240
```
As can be seen, the accuracy here is slightly higher than in the previous task. This tells us that when stopwords and words that are either very frequent or very rare are removed, it becomes easier to accurately classify horoscopes, although not much.

### Task 3
When the script is run, this is printed:
```
[INFO] Relative accuracy: 0.11274131274131274
[INFO] Accuracy in instances: 292
```
Here, the zero rate is 8.4%, which means that it is also very difficult to classify horoscopes based on their content using Naive Bayes when you do it to all the signs. However, there is still some connection, as the accuracy did turn out slightly higher than the zero rate. 