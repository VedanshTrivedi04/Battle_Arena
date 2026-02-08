from enemy import Enemy
from zomby import Zombiee
from ogre import Ogre

def battle(e1:Enemy , e2: Enemy):
    e1.talk()
    e2.talk()
    while e1.health_points>0 and e2.health_points>0:
        print('----------------')
        e1.special_attack()
        e2.special_attack()
        print(f'{e1.get_type_of_enemy()}:{e1.health_points} HP left')
        print(f'{e2.get_type_of_enemy()}:{e2.health_points} HP left')
        e1.attack()
        e2.health_points-=e1.attack_damage
        e2.attack()
        e1.health_points-=e2.attack_damage
        # print('----------------')
    if e2.health_points>0:
        print ("enimy 2 wins ")
    else:
        print ("enimy 1 wins ")


zombiee=Zombiee(10,1)
ogre=Ogre(20,3)

battle(zombiee,ogre) 
 
