import random

name=input('what is your name: ')
damage=random.randint(1,20)
damage2=random.randint(1,35)

hero={
    'name':name,
    'hp':100,
    'damage':damage
}

monster={
    'name':'khomeni',
    'hp':100,
    'damage':damage2
}

def attack(damagehero,damagemonster):
    monster['hp']= monster['hp']-damagehero
    hero['hp']=hero['hp']-damagemonster
    return monster['hp'],hero['hp']

while True:
    try:
        print('hp',name,': ',hero['hp'],'khomeni hp:',monster['hp'])
        answer=int(input('attack=1 , defend=2 , out=3 '))
        
        if answer not in [1,2,3]:
            print('please 1,2,3')
            continue
        
        if answer==1:
            attack(damage,damage2)
        
            if hero['hp']<=0:
                print('oh no you lost')
                break
        
            elif monster['hp']<=0:
                print('wooooooo you win')
                break
        
        elif answer==2:
            hero['hp']=hero['hp']+(20-random.randint(1,18))
        
        elif answer==3:
            print('youre too scared to fight')
            break 
    
    except ValueError:
        print('please enter a number :')
        continue
