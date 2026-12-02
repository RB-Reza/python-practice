class Hero:
    def __init__(self,name,hp,damage):
        self.name=name
        self.hp=hp
        self.damage=damage
    def attack_monster(self,damage_monster):
        self.hp-=damage_monster
        return('oh no your took damage ')
    def __str__(self):
        return(f' Name : {self.name} , Hp : {self.hp} ')

hero1=Hero('Reza',100,10)
monster1=Hero('khomeni',150,5)
print(hero1)
print(monster1)
print(hero1.attack_monster(5))
print(monster1.attack_monster(10))
print(hero1)
print(monster1)
class HelperHero(Hero):
    def attack_hero(self,damage_hero):
            self.hp-=damage_hero
            return('oh no your took dameg ')
    def __str__(self):
         return(f'Helper Hero : {self.name} , Hp : {self.hp} ')
monster1=HelperHero('khomeni',150,5)

hero2=HelperHero('Ali',100,10)
print(monster1.attack_hero(10))
print(monster1)  
