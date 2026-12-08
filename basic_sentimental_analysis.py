#basic sentimental analysis using basic NLP
def NLP(lst):
    datasets = {('i','love','music'):"positive",("i","love","singing"):"positive",("i","hate","music"):"negative",("i",'hate','singing'):'negative'}
    positive_pred = 0.5
    negative_pred = 0.5
    vocabulary = set()
    for i in datasets:
        for j in i:
            vocabulary.add(j)
    pos_freq = {}
    neg_freq = {}
    #positive
    for i in vocabulary:
        c = 0
        for j in datasets:
            if datasets[j]=="positive":
                c += j.count(i)
            pos_freq[i]=c
    #negative
    for i in vocabulary:
        c=0
        for j in datasets:
            if datasets[j]=="negative":
                c += j.count(i)
               
            neg_freq[i]=c
    
    pos_tot = sum(pos_freq.values())
    neg_tot = sum(neg_freq.values())
    #laplace smoothing
    l = lst.lower().split()
    neg_pred = negative_pred
    pos_pred = positive_pred
    for i in l:
        if i in pos_freq:
            pos_pred *= (pos_freq[i]+1)/(pos_tot+len(vocabulary))
        else:
            pos_pred *= (1)/(pos_tot+len(vocabulary))
        if i in neg_freq:
            neg_pred *= (neg_freq[i]+1)/(neg_tot+len(vocabulary))
        else:
            neg_pred *= (1)/(neg_tot+len(vocabulary))
    if pos_pred > neg_pred:
        print("Positive!!")
    elif neg_pred > pos_pred:
        print("Negative!!")
    else:
        print("Neutral")

n = input("Enter a sentence for sentimental analysis: ")
NLP(n)
            
        
        
    
    
            
