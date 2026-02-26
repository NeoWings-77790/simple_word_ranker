import time
memo=dict()
def fact(x):
    p=1
    for i in range(1,x+1):
        p*=i
    return p
def repfact(x):
    if x in memo:
        return memo[x]
    else:
        rlist=[]
        rfact=1
        for i in x:
            if x.count(i)>1:
                rlist.append(i)
            rlist=list(set(rlist))
        for j in rlist:
            rfact*=fact(x.count(j))
        return rfact
def ranker(x):
    word=x.upper()
    wordrev=word[::-1]
    wordsort=sorted(list(word))
    suplist=[]
    rank=0
    for i in range(len(word)):
        count=0
        rep=1
        slice=word[i: ]
        for j in slice:
            if wordsort.index(word[i])> wordsort.index(j):
                count+=1
        rep=repfact(slice)
        suplist.append(count/rep)
    c=0
    for i in range(len(word)-1,-1,-1):
        rank+=fact(i)*suplist[c]
        c+=1
    rank+=1   
    return rank
ch='Y'
while ch not in ['n','N']:
    if ch in ["y","Y"]:
        word=input("Word to rank:")
        if len(word)!=0:
            total=fact(len(word))/repfact(word)
            rank=ranker(word)
            print(f"The rank of the word '{word}' is {rank:n}. {total:n} different words can be made by rearranging the letters of '{word}'.")
            time.sleep(1)
        else:
            print("Invalid Input (None given).")
        time.sleep(0.5)
    else:
        print("Invalid Input.")
        time.sleep(0.5)
    ch=input("Enter y/Y to continue. Enter n/N to quit.")
print("Session Ended.")
time.sleep(1)