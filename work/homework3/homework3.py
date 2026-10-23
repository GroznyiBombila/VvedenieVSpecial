'''nothing'''
class User:
    def __init__(self,max_hp: int=100,inventory_size: int=5,alive: bool=True):
        self.max_hp=max_hp
        self.hp=max_hp
        self.inventory_size=inventory_size
        self.position = (0,0)
        self.inventory= [None]* inventory_size
        self.alive=alive

    def move(self,new_x: int, new_y: int):
        self.position=(new_x,new_y)

    def take_damage(self,amount: int):
        self.hp=max(0,self.hp-amount)
        if self.hp==0:
            self.alive=False

    def pick_up(self):

    def throw(self):

    def sort_inv(self):

    


