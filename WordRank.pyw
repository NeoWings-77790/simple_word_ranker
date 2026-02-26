from tkinter import *
root=Tk()
root.configure(bg="black")
root.resizable(False, False)
memo=dict()
def fact(x):
    if x in memo:
        return memo[x]
    else:
        p=1
        for i in range(1,x+1):
            p*=i
        memo[x]=p
        return p
def repfact(x):
    rlist=[]
    rfact=1
    for i in x:
        if x.count(i)>1:
            rlist.append(i)
        rlist=list(set(rlist))
    for j in rlist:
        rfact*=fact(x.count(j))
    return rfact
#Finds the rank of any string 
def ranker(x):
    word=x.upper()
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
#Code for when enter button is pressed
def calc():
    word=strinput_value.get()
    rank=ranker(word)
    total=fact(len(word))/repfact(word)
    b.delete("1.0",END)
    e.delete("1.0",END)
    if len(word)!=0:
        b.insert(END,int(rank))
        e.insert(END,int(total))
    else:
        b.insert(END,"ERROR")
        e.insert(END,"ERROR")
#GUI element definitions
root.title("Rank of the Word")
root.geometry("300x70")
a=Label(root,text="Enter your word:",bg="black",fg="white")
b=Text(root,height=1,width=15)
c=Label(root,text="Rank of your word:",bg="black",fg="white")
d=Label(root,text="Total number of words:",bg="black",fg="white")
e=Text(root,height=1,width=15)
enterbutton = Button(root, text = "Enter", command=calc,bg="grey",fg="white")
strinput_value=StringVar()
strinput=Entry(root,width=20,textvariable=strinput_value)

#arrange elements
a.grid(column=0,row=0)
b.grid(column=1,row=2)
c.grid(column=0,row=2)
d.grid(column=0,row=3)
e.grid(column=1,row=3)
strinput.grid(column=1,row=0)
enterbutton.grid(column=2,row=0)

#open window
root.mainloop()