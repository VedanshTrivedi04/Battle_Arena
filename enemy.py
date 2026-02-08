class Enemy:
    #using __ we can make any attribute as the private attribute 
    #in this we use geeter and setter to set and get the private attrivbute 
   
    #we create a constructor of typw parameterize constructor
    def __init__(self,type_of_enemy,health_points,attack_damage ):
        self.__type_of_enemy= type_of_enemy
        self.health_points= health_points
        self.attack_damage=attack_damage

    def talk(self):
        print(f' I am a {self.__type_of_enemy}. be prepare for the fight!')

    def walk_forward(self):
        print(f'{self.__type_of_enemy} move closer to you.')
    
    def attack(self):
        print(f'{self.__type_of_enemy} attack for {self.attack_damage} damage ')
    
    def get_type_of_enemy(self):
        return self.__type_of_enemy
    
    def special_attack(self):
        print ("Enimy has no special ability")