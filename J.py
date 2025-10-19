class node:
    value: str
    left = None
    right= None

    def __init__(self, value) -> None:
        self.value = value

    def appendRight(self, key, value):
        if  self.value == key:
            if self.right == None:
                self.right= node(value)
                return 
            else:
                self.appendRight(key=key, value=value)
        else:
            self.appendRight(key=key, value=value)
        
    def appendLeft(self, key, value):
        if  self.value == key:
            if self.left == None:
                self.left = node(value)
                return 
            else:
                self.appendLeft(key=key, value=value)
        else:
            self.appendLeft(key=key, value=value)
        



    def findRanking(self, Node key):
        if self.left == None:
            return 
        else:
            findRanking()
        if self.right == None:
            return 
        
        



    


n = int(input())


rootNodeRanking = node("-")

for i in range(n):
    rule = input().split()
    if rootNodeRanking.value == "-":
        rootNodeRanking = node(rule[0])

    match rule[1]:
        case "<":
            #INSERT TO LEFT
            print()
        case ">":
            #INSERT TO RIGHT





    
