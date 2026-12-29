# Python Dictionary from Lists

def dictFromLists(names, marks):
    # code here 
    d = {}
    for ch,n in zip(names,marks):
        d[ch] = n
    return d
    
