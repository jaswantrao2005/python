# python object oriented pogram


# 1  

class Phone:

    def set_color(self,color):
        self.color=color

    def set_cost(self,cost):
        self.cost=cost

    def show_color(self):
        return self.color

    def show_cost(self):
        return self.cost
        
    def make_call(self):
        print("make a call ")

    def play_game(self):
        print("play game")

p1=Phone()

p1.set_color("red")
p1.set_cost(3456789)
print(p1.show_color())
print(p1.show_cost())
print(p1.make_call())
print(p1.play_game())