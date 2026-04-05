#1 

class Queue:
    def __init__(self):
        self.queue=[]
    def enqueue(self,item):
        self.queue.append.item(item)
    def dequeue(self):
        if len(Queue)<1:
            return None 
        else :
            return self.queue.pop(0)
        
    def display(self):
        print(self.queue)

    def size(self):
        return  len(self.queue)


        
    