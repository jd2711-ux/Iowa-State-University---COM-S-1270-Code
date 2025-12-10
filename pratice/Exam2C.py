

def frequentWords(s):
    
    punctuation_chars=['.',',','!','?']
    s = s.lower()
    cleaned=""
    for char in s:
        if char not in punctuation_chars:
            cleaned+=char
    words=cleaned.split()
    freq={}
    for word in words:
        if word in freq:
            freq[word]+=1
        else:
            freq[word]+=1
    return freq







def main():
    print(frequentWords("The cat and the dog."))

if __name__=="__main__":
    main()