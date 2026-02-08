from enemy import Enemy
import random

class Zombiee(Enemy):

    def __init__(self,  health_points, attack_damage):
        super().__init__(
            type_of_enemy='Zombiee', 
            health_points=health_points,
            attack_damage=attack_damage
                         )
    
    

    def spread_desies(self):
        print("The zombiee is trying to spread infection.")

    def special_attack(self):
        did_special_attack=random.random()<0.50
        if did_special_attack:
            self.health_points+=2
            print('zombiee is reggenrate 2 HP!')