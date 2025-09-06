This code does this and this:
    def tokenizer(text, lower=True, stopword=True):
        """ String tokenization with optional and casefolding and stopword filetering
        
        
        """
        if stopword:
            stopwordlist = stopwords()
            tokens = [token for token in text.lower().split(' ') if token not in stopwordlist]

        elif lower:
            tokens = text.lower