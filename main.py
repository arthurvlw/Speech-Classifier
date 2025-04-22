import re
import sys
import os
import math#added this for log
from collections import defaultdict # added for error of missing words 

class SpamDetector:
    """
    A spam detector implemented using Naive Bayes. 
    Be sure to use instance variables (i.e. self.foo) to store data, do not 
    declare these variables outside of methods, as that will make them 
    static class variables.
    """
    
    def __init__(self):
        self.spam_word_count = defaultdict(int)# how often word show up in spam messages
        self.ham_word_count = defaultdict(int)
        self.spam_count = 0 # number of spam messages
        self.ham_count = 0
        self.total_spam_words = 0 #log_p_word_given_spam
        self.total_ham_words = 0
        #pass
    
    def train(self, spam_messages, ham_messages):
        """
        Count the number of times each word occurs in each set of messages
        in order to precompute the values for the methods below
        """
        self.spam_count = len(spam_messages)
        self.ham_count = len(ham_messages)
        
        for message in spam_messages:
            for word in message:
                self.spam_word_count[word] +=1
        
        for message in ham_messages:
            for word in message:
                self.ham_word_count[word] +=1

        self.total_ham_words = sum(self.ham_word_count.values()) # gets total number of values from dictionary
        self.total_spam_words = sum(self.spam_word_count.values())
        #pass
    
    def log_p_spam(self):
        """
        returns log p(spam)
        this method should never return 0
        """
        if self.spam_word_count == 0:
            print("0 in log_p_spam")

        return math.log(self.spam_count/ (self.spam_count + self.ham_count))
        #pass
    
    def log_p_ham(self):
        """
        returns log p(ham)
        this method should never return 0
        """
        if self.ham_word_count == 0:
            print("0 in log_p_ham")

        return math.log(self.ham_count/ (self.spam_count + self.ham_count))
        #pass
    
    def log_p_word_given_spam(self, word):
        """
        returns log p(word | spam)
        this method should never return 0
        """ 
        # wordcount / total
        wordcount = self.spam_word_count[word] + 1
        total = self.total_spam_words + len(self.spam_word_count)
        if wordcount == 0:
            print("ERROR: returning 0 at log_p_word_given_spam")
        
        return math.log(wordcount/total)

        #pass
    
    def log_p_word_given_ham(self, word):
        """
        returns log p(word | ham)
        this method should never return 0
        """
        # wordcount / total
        wordcount = self.ham_word_count[word] + 1
        total = self.total_ham_words + len(self.ham_word_count)
        if wordcount == 0:
            print("ERROR: returning 0 at log_p_word_given_ham")
        
        return math.log(wordcount/total)

        #pass
    
    def is_spam(self, message):
        """
        Takes a list of words and returns True if the message is more likely
        Spam than ham, and False otherwise
        """

        spam = self.log_p_spam()
        ham = self.log_p_ham()

        for word in message:
            spam += self.log_p_word_given_spam(word)
            ham += self.log_p_word_given_ham(word)
        
        if spam > ham:
            return True
        else:
            return False

        #pass
    
    def predict_all(self, messages):
        """
        Takes a list of test messages and calls predict on each
        Returns the result
        """
        predictions = []
        for message in messages:
            predictions.append(self.is_spam(message))
        return predictions
    
def load(fname, stop_words):
    """
    Load, tokenize and clean a text file
    Removes uninformative words called "stop words" from the text
    """
    
    with open(fname) as f:
        text = f.read().split('===')
    
    tokens = []
    
    for doc in text: 
        tok = re.split(r'[ \n\t.,:!\?\;\-\“\”\(\)]+', doc.lower())
        tok = [t for t in tok if t != '' and t not in stop_words]
        tokens.append(tok)
        
    return tokens

def score(pred, true):
    """
    Return the accuracy score for pred and true
    """
    return sum([1 if p == t else 0 for p,t in zip(pred, true)]) / len(pred)

# main method: don't edit
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Please run as `python spam_detection.py datadir` where datadir "
              + "is the directory with your data files")
    
    else:
        data_dir = sys.argv[1]
    
        with open(os.path.join(data_dir, 'stop_words.txt'), encoding='latin1') as f:
            stop_words = set(f.read().split('\n'))
        spam = load(os.path.join(data_dir, 'spam.txt'), stop_words)
        ham = load(os.path.join(data_dir, 'ham.txt'), stop_words)
        model = SpamDetector()
        model.train(spam, ham)
        test = load(os.path.join(data_dir, 'test.txt'), stop_words)
        with open(os.path.join(data_dir, 'labels.txt')) as f:
            labels = [a == 'Spam' for a in f.read().split('\n')]
        predictions = model.predict_all(test)
        score(predictions, labels)
        #print("Score: ", score(predictions,labels)) #added for testing
