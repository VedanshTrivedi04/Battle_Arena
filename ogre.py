from enemy import Enemy
import random

class Ogre(Enemy):
    def __init__(self,  health_points, attack_damage):
        super().__init__(type_of_enemy="Oger",
                         health_points=health_points,
                         attack_damage=attack_damage)
        
        def talk():
            print ("Oger is slaming all around!")

        def special_attack(self):
            did_special_attack=random.random()<0.20
            if did_special_attack:
                self. attack_damage +=4
                print('Oger attack damage is increased by 4')