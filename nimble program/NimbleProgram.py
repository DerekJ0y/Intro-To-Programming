from PIL import Image  # needs pillow to work
from PIL import ImageDraw
from PIL import ImageFont
import os
# Race Dictionary
races = {'stoatling':'Size: Small Whenever you make a single-target attack against a creature larger than you, roll 1 additional d6 for each size category it is larger. They do the same.', 
        'orc':'Size: Medium When you would drop to 0 HP, you may set your HP to LVL instead, 1/Safe Rest. +1 Might. You know Goblin if your INT is not negative (but you call it Orcish, of course).',
        'turtlefolk':'Size Small/Medium +4 Armor, -2 speed.',
        'goblin':'Size Small Move 2 spaces free after becoming target of attack or negative effect (after damage, ignoring difficult terrain)',
        'gnome':'Size Small Can move 2 spaces for free after you become the target of an attack or negative effect (after damage, ignoring difficult terrain). You know Goblin if your INT is not negative.',
        'birdfolk':'Size Small/Medium You have a fly Speed as long as you are wearing armor no heavier than Leather. Crits against you are Vicious (the attacker rolls 1 additional die). Forced movement moves you twice as far.',
        'changling':'Size Medium +2 shifting skill points. You may take on the appearance of any ancestry. When you do, you may place your 2 shifting skill points into any 1 skill. 1/day.',
        'human':'Size medium +1 to all skills and Initiative.',
        'wyrdling':'Size Small Whenever you or a willing ally within Reach 6 casts a tiered spell, you may allow them to roll on the Chaos Table. 1/encounter.',
        'fiendkin':'Size Medium 1 of your neutral saves is advantaged instead. You know Infernal if your INT is not negative.',
        'dwarf':'Size Medium +2 max Hit Dice, +1 max Wounds, -1 Speed. You know Dwarvish if your INT is not negative.',
        'beastfolk':'Size Medium When you move at least 4 spaces, you can push a creature in your path. Medium: 1 space; Small/Tiny: up to 2 spaces. 1/turn.',
        'ratFolk':'Size Small Gain +2 armor if you moved on your last turn.',
        'bunbun':' Size SmallBefore Interposing or after Defending (after damage), hop up to your Speed in any direction for free, 1/encounter.',
        'halfling':'Size Small +1 to Stealth. If you fail a save, you can succeed instead, 1/Safe Rest.',
        'elf':'Size Medium Advantage on Initiative, +1 Speed. You know Elvish if your INT is not negative.',
        'planarbeing':'Size Medium Whenever you Defend, you can gain 1 Wound to temporarily phase out of the material plane and ignore the damage. -2 max Wounds.',
        'dryad':'Size Small/Medium Whenever an enemy causes you one or more Wounds, you excrete soporific spores: all adjacent enemies are Dazed. You know Elvish if your INT is not negative.',
        'kobold':'Size Small Force an enemy to reroll a non-critical attack against you, 1/encounter. +3 to Influence friendly characters. Advantage on skill checks related to dragons. You know Draconic if your INT is not negative.',
        'half-giant':'Size Large Force an enemy to reroll a crit against you, 1/encounter. +2 Might. You know Dwarvish if your INT is not negative.',
        'oozeling':'Size Small/Medium Increment your Hit Dice one step (d6 » d8 » d10 » d12 » d20); they always heal you for the maximum amount. Magical healing always heals you for the minimum amount.',
        'crystalborn':'Size Medium When you Defend, gain KEY armor and deal KEY damage back to the attacker. 1/encounter.',
        'celestial':"Size Medium Your disadvantaged save is Neutral instead. You know Celestial if your INT is not negative.",
        'dragonborn':'Size Medium +1 Armor. When you attack: deal an additional LVL+KEY damage (ignoring armor) divided as you choose among any of your targets; recharges whenever you Safe Rest or gain a Wound. You know Draconic if your INT is not negative.'}
# class Dictionary
classes = {'berserker':{'hit die':'1d12', 'starting hp':'20', 'key stats':'str and dex', 'saves':'+str -int', 'armor':'none', 'lvl 1 ability':'Rage(1/turn) Action: Roll a Fury Die (1d4) and set it aside. Add it to every STR attack you make. You can have a max of KEY Fury Dice; they are lost when your Rage ends. When you are attacked, you may expend 1 or more Fury Dice to reduce the damage taken by STR+DEX for each die spent.','Gear':'Battleaxe, Rations (meat), Rope (50 ft.)'},
           'commander':{'hit die':'1d10', 'starting hp':'17', 'key stats':'str and int', 'saves':'+str -dex', 'armor':'mail, shield', 'lvl 1 ability':"Coordinated Strike!: Gain the Coordinated Strike! Commander's Order.(Coordinated Strike!(1/round) Free action: you and an ally within 6 spaces both immediately make a weapon attack or cast a cantrip for free. You can do this INT times/Safe Rest.)",'Gear':'Hand Axe, Javelins (4), Rusty Mail'},
           'hunter':{'hit die':'1d8', 'starting hp':'13', 'key stats':'dex and wil', 'saves':'+dex -int', 'armor':'leather', 'lvl 1 ability':"Hunter's Mark Action: A creature you can see is marked as your quarry for 1 day (or until you mark another creature). It can't be hidden from you, and your attacks against it gain your choice of advantage OR +LVL damage (choose before each attack). Forager: Gain advantage on skill checks to find food and water in the wild.",'Gear':'Shortbow, Cheap Hides, Dagger, Hunting Trap'},
           'mage':{'hit die':'1d6', 'starting hp':'10', 'key stats':'int and wil', 'saves':'+int -str', 'armor':'cloth', 'lvl 1 ability':"Elemental Spellcasting: You know Fire, Ice, and Lightning cantrips.",'Gear':"Adventurer's Garb, Staff, Soap"},
           'oathsworn':{'hit die':'1d10', 'starting hp':'17', 'key stats':'str and wil', 'saves':'+int -str', 'armor':'cloth, leather, mail, shield', 'lvl 1 ability':"Radiant Judgment: Whenever an enemy attacks you, if you have no Judgment Dice, roll your Judgment dice (2d6). On your next melee attack this encounter, if you hit, deal that much additional radiant damage. The dice are expended whether you hit or miss. Lay on Hands: Gain a magical pool of healing power equal to 5xLVL, recharges on a Safe Rest. Action: Touch a target and spend any amount of remaining healing power to restore that many HP.",'Gear':"Mace, Rusty Mail, Wooden Buckler, Manacles"},
           'shadowmancer':{'hit die':'1d8', 'starting hp':'13', 'key stats':'int and dex', 'saves':'+int -wil', 'armor':'cloth', 'lvl 1 ability':"Shadow Blast: (Necrotic cantrip) Action: (1/turn) Range: 8. Damage: 1d12+KEY. High Levels: +1d12 damage every 5 levels. Summon Shadows: (Necrotic cantrip) Action: Summon a shadow minion within Reach 1 (max of INT or LVL minions). Action: (1/turn) Command ALL of your minions to move 6 then attack (Reach 1, 1d12 each). High Levels: +1 Reach every 5 levels.",'Gear':"Adventurer's Garb, Sickle, Shovel"},
           'sheperd':{'hit die':'1d10', 'starting hp':'17', 'key stats':'wil and str', 'saves':'+wil -dex', 'armor':'mail, shield', 'lvl 1 ability':"Keeper of Life & Death You know Radiant and Necrotic cantrips. Searing Light (WIL times/Safe Rest) Action: Heal or Inflict grievous injuries: Heal WIL d8 HP to a Dying creature within Reach 6, OR Inflict WIL d8 radiant damage to an undead or Bloodied enemy within Reach 6.",'Gear':"Rusty Mail, Mace, Wooden Buckler, Bell"},
           'songweaver':{'hit die':'1d8', 'starting hp':'13', 'key stats':'wil and int', 'saves':'+wil -str', 'armor':'cloth, leather', 'lvl 1 ability':"Wind Spellcasting: You know cantrips from the Wind school and 1 other school of your choice. You also know the cantrip Vicious Mockery: (Wind cantrip) Action: Range: 12. Damage: 1d4+INT psychic (ignoring armor). On hit: the target is Taunted during their next turn. High Levels: +2 damage every 5 levels. Songweaver's Inspiration: (2xWIL times/Safe Rest) Free Reaction: Allow an ally to reroll a single die related to an attack or save (must keep either result).",'Gear':"Adventurer's Garb, Instrument, Dagger, Mirror"},
           'stormshifter':{'hit die':'1d8', 'starting hp':'13', 'key stats':'wil and dex', 'saves':'+wil -str', 'armor':'cloth, leather', 'lvl 1 ability':"Master of Storms: You know cantrips from the Lightning and Wind schools. Beastshift: Action: You can transform into a harmless beast (squirrel, pigeon, etc.). While transformed, you can speak with animals. This form lasts until you drop to 0 HP, cast a spell, or if you end it on your turn for free. You have DEX Beastshift charges; they reset on a Safe Rest.",'Gear':"Cheap Hides, Staff, Strange Plant"},
           'the cheat':{'hit die':'1d6', 'starting hp':'10', 'key stats':'dex and int', 'saves':'+dex -wil', 'armor':'leather', 'lvl 1 ability':"Sneak Attack: (1/turn) When you crit, deal +1d6 damage. Vicious Opportunist: (1/turn) When you hit a Distracted target with a melee attack, you may change the Primary Die roll to whatever you like (changing it to the max value counts as a crit). A target is Distracted if it is adjacent to or Taunted by an ally, or if it cannot see you..",'Gear':"2 Daggers, Sling, Cheap Hides, Chalk"},
           'zephyr':{'hit die':'1d8', 'starting hp':'13', 'key stats':'dex and str', 'saves':'+dex -int', 'armor':'none', 'lvl 1 ability':"Iron Defense: Your armor equals DEX+STR as long as you are unarmored. Swift Fists: Your unarmed strikes are not subject to disadvantage imposed by Rushed Attacks, and their damage is 1d4+STR.",'Gear':"Staff, Traveling Robes & Sandals"}}
# background dictionary
backgrounds= {'taste for the finer things':'Advantage on Influence checks with the upper class.',
              '(secretly) undead':'You are immune to disease and do not need to eat, drink, or breathe. Children, animals, and Celestials are uneasy in your presence; many will be horrified to discover your true nature.',
              'wily underdog':'(requires 0 or negative str) Reroll a failed str-related roll and use another stat instead, 1/day.',
              'academy dropout':'Learn any 1 Utility Spell.',
              'wild one':'+1 Naturecraft. While Field Resting, roll your Hit Dice with advantage while in the wild.',
              'survivalist':'You never run out of your own personal rations. Advantage against poison saves. +1 max Hit Die.',
              'accidental acrobat':'(requires 0 or negative dex) Reroll a failed dex-related roll you may roll it again. If you still fail, the consequences are BAD.',
              'history buff':'Advantage on all Lore checks related to knowledge about items, facts, or events that happened more than 100 years ago.',
              'home at sea':'Recover twice as many Wounds and HP while resting on a ship or near water. Advantage on water-related skill checks.',
              'back out of retirement':"You've forgotten more than most adventurers these days know! Talk with your GM, what made you come out of retirement? Let's see if I remember how to do this: You may gain 1 Wound to use an ability or cast a spell as if you were 1 level higher. These old bones: Your age has long since started to show. -1 max Wounds.",
              'tradesman':'Choose a profession (Baker/Cook, Smith, Stonemason, Weaver, Leatherworker, etc.). Checks you make related to that profession are made with advantage. You also retain special knowledge related to your profession.',
              "so dumb I'm smart sometimes":'(requires 0 or negative int) Reroll an INT-related skill check, 1/day. Reroll a failed INT save with advantage, 1/Safe Rest.',
              'haunted past':'Advantage against fear.  Advantage on checks to know or obtain gossip for events that will soon happen or have happened less than 1 year ago.',
              'bumblewise':'(requires 0 or negative wil) A result of 1 or less on any WIL-related roll counts as a natural 20.',
              'acrobat':'Half damage from falling and forced movement.',
              'fey touched':'You take half damage from all magical effects, double from weapons made of metal.',
              'made a bad choice':'Start with 500 or 1000 extra gold, or an uncommon/rare magical item.  Gain an equally powerful curse or enemy who wants it back. If you choose this background, your GM may allow you to choose another.',
              '(former) con artist':'You can forge most documents or mimic voices flawlessly. You have a criminal contact in most major cities. However, your reputation often precedes you—until you prove yourself to be trustworthy.',
              'at home underground':"You can dig twice as fast as others. Safe resting locations underground always count as Lavish lodging for you. You struggle to rest (INT save) while it's raining. 'Water… from the SKY?!'",
              "what? i've been around":"1/per location (or at the GM's discretion). You happen to know JUST the person who has the information you're looking for, or could get you out of a jam, and… Roll 1d20: 1-5. They want you DEAD. 6-12. You owe them money. 3-19. They can be convinced to help you.. 20. They are your biggest fan/are madly in love with you.",
              'devoted protector':'Choose 1 ally in your party. You can survive +3 max Wounds as long as they are nearby. Whenever they take a Wound, you do too.',
              'fearless':'You are immune to the Frightened condition. +1 Initiative. -1 Armor.',
              'raised by goblins':'You speak Goblin natively. You automatically notice and can avoid crudely-made traps and have advantage to notice and disarm more sophisticated traps.'}
# stat dictionary
stats= {'standard':'+2, +2, 0, -1',
        'balanced':'+2, +1, +1, 0',
        'min-max':'+3, +1, -1, -1'}
def race_option():
    for race in races.keys():
        print(race)

def class_option():
    for classe in classes.keys():
        print(classe)

def background_option():
    for background in backgrounds.keys():
        print(background)
def stat_option():
    for stat in stats.keys():
        print(stat)


print('This program is used to create a playable level one class for the TTRPG Nimble.')

print('First we are going to have you choose a race for your character to be. There are 20 races also known as ancestries.' ) # Race chose
print('Your race options are: ')
print('')
race_option()
choose=input('Would you like to see the descriptions of the races or would you like to choose the race (bio or choose): ').lower()
while choose =='bio':
    race= input('What race would you like to see the description of (name of the race or end): ').lower()
    while race != 'end':
        print(races[race])
        race= input('What race would you like to see the description of (name of the race or end): ').lower()
    choose =input('Would you like to pick your race now (bio or choose): ').lower()

if choose == 'choose':
    race_chose= input('What race would you like to choose: ').lower()
else:
    print('Invalid Syntax') # https://replit.com/discover/how-to-end-a-program-in-python
    exit()
os.system('cls')
print('Seacond we are going to have you choose a class for your character to be. There are 12 classes' ) # Class chose
print('Your class options are: ')
print('')
class_option()
choose=input('Would you like to see the descriptions of the classes or would you like to choose the class (bio or choose): ').lower()
while choose =='bio':
    Class= input('What class would you like to see the description of (name of the class or end): ').lower()
    while Class != 'end':
        print(classes[Class])
        Class= input('What class would you like to see the description of (name of the class or end): ').lower()
    choose =input('Would you like to pick your class now (bio or choose): ').lower()

if choose == 'choose':
    class_chose= input('What class would you like to choose: ').lower()
else:
    print('Invalid Syntax')
    exit()
os.system('cls')
print('Third we are going to have you choose a background for your character to be. There are 23 backgrounds. These are mostly used for roleplaying perposes. But, there are some that have characters changes.' ) # Background chose
print('Your background options are: ')
print('')
background_option()
choose =input('Would you like to see the descriptions of the backgrounds or would you like to choose the background (bio or choose): ').lower()

while choose =='bio':
    background= input('What background would you like to see the description of (name of the background or end): ').lower()
    while background != 'end':
        print(backgrounds[background])
        background= input('What background would you like to see the description of (name of the background or end): ').lower()
    choose =input('Would you like to pick your background now (bio or choose): ').lower()

if choose == 'choose':
    background_chose= input('What background would you like to choose: ').lower()
else:
    print('Invalid Syntax')
    exit()
os.system('cls')
print('Fourth we are going to have you choose a stat spread for your character to be. There are only 3 options' ) # stat chose
print('Your stat options are: ')
print('')
stat_option()
choose =input('Would you like to see the descriptions of the stat spread or would you like to choose the stat spread (bio or choose): ').lower()

while choose =='bio':
    stat= input('What stat would you like to see the description of (stat spread or end): ').lower()
    while stat != 'end':
        print(stats[stat])
        stat= input('What stat spread would you like to see the description of (stat spread or end): ').lower()
    choose =input('Would you like to pick your stat now (bio or choose): ').lower()

if choose == 'choose':
    stat_chose= input('What stat spread would you like to choose: ').lower()
else:
    print('Invalid Syntax')
    exit()

name = input('What name would you like your character to be called(max 22): ').capitalize()
name_count= len(name)
if name_count>22:
    print('Too many characters please type in only 22 max')
nickname=input('What nickname would you like your character to be called(Max 22): ').capitalize()
nickname_count= len(nickname)
if nickname_count>22:
    print('Too many characters please type in only 22 max')
max_wounds=6
speed=6
# if standard was chosen
if stat_chose == 'standard':
    str__=input('which stat number option would you like to have for strength (+2, +2, 0, -1): ')
    if str__=='+2':
        str__=int(str__)
    if str__=='0':
        str__=int(str__)
    if str__=='-1':
        str__=int(str__)
        
    dex__=input('which stat number option would you like to have for dexterity (do not use the number used for strength) (+2, +2, 0, -1): ')
    if dex__=='+2':
        dex__=int(dex__)
    elif dex__=='0':
        dex__=int(dex__)
    elif dex__=='-1':
        dex__=int(dex__)

    int__=input('which stat number option would you like to have for intelligence (do not use the number used for strength or dexterity) (+2, +2, 0, -1): ')
    if int__=='+2':
        int__=int(int__)
    elif int__=='0':
        int__=int(int__)
    elif int__=='-1':
        int__=int(int__)

    wil__=input('which stat number option would you like to have for will (please use the last stat number) (+2, +2, 0, -1): ')
    if wil__=='+2':
        wil__=int(wil__)
    elif wil__=='0':
        wil__=int(wil__)
    elif wil__=='-1':
        wil__=int(wil__)
# if balanced was chosen
if stat_chose == 'balanced':
    str__=input('which stat number option would you like to have for strength (+2, +1, +1, 0): ')
    if str__=='+2':
        str__=int(str__)
    if str__=='+1':
        str__=int(str__)
    if str__=='0':
        str__=int(str__)
        
    dex__=input('which stat number option would you like to have for dexterity (do not use the number used for strength) (+2, +1, +1, 0): ')
    if dex__=='+2':
        dex__=int(dex__)
    elif dex__=='+1':
        dex__=int(dex__)
    elif dex__=='0':
        dex__=int(dex__)

    int__=input('which stat number option would you like to have for intelligence (do not use the number used for strength or dexterity) (+2, +1, +1, 0): ')
    if int__=='+2':
        int__=int(int__)
    elif int__=='+1':
        int__=int(int__)
    elif int__=='0':
        int__=int(int__)

    wil__=input('which stat number option would you like to have for will (please use the last stat number) (+2, +1, +1, 0): ')
    if wil__=='+2':
        wil__=int(wil__)
    elif wil__=='+1':
        wil__=int(wil__)
    elif wil__=='0':
        wil__=int(wil__)
# if min-max was chosen
if stat_chose == 'min-max':
    str__=input('which stat number option would you like to have for strength (+3, +1, -1, -1): ')
    if str__=='+3':
        str__=int(str__)
    if str__=='+1':
        str__=int(str__)
    if str__=='-1':
        str__=int(str__)
        
    dex__=input('which stat number option would you like to have for dexterity (do not use the number used for strength) (+3, +1, -1, -1): ')
    if dex__==str__:
        print('stat already used')
        exit()
    if dex__=='+3':
        dex__=int(dex__)
    elif dex__=='+1':
        dex__=int(dex__)
    elif dex__=='-1':
        dex__=int(dex__)
    int__=input('which stat number option would you like to have for intelligence (do not use the number used for strength or dexterity) (+3, +1, -1, -1): ')
    if int__==str__ or int__==dex__:
        print('stat already used')
        exit()
    if int__=='+3':
        int__=int(int__)
    elif int__=='+1':
        int__=int(int__)
    elif int__=='-1':
        int__=int(int__)

    wil__=input('which stat number option would you like to have for will (please use the last stat number) (+3, +1, -1, -1): ')
    if wil__==str__ or wil__==dex__ or wil__==int__:
        print('stat already used')
        exit()
    if wil__=='+3':
        wil__=int(wil__)
    elif wil__=='+1':
        wil__=int(wil__)
    elif wil__=='-1':
        wil__=int(wil__)

# getting inicial numbers for skills from stats
arcana=int__
examination=int__
finesse=dex__
influence=wil__
insight=wil__
lore=int__
might=str__
naturecraft=wil__
perception=wil__
stealth=dex__
initiative=dex__
armor=dex__

print(f'Right now your skills are \nArcana: {arcana}\nExamination: {examination}\nFinesse: {finesse}\nInfluence: {influence}\nInsight: {insight}\nLore: {lore}\nMight: {might}\nNaturecraft: {naturecraft}\nPerception: {perception}\nStealth: {stealth}')
print('You have 4 points into skills of your chose: ')
skill1=input('What skill do you want to add the first point(you can add stats to a skill more then ones)').lower()
if skill1== 'arcana':
    arcana=arcana+1
elif skill1=='examination':
    examination=examination+1
elif skill1=='finesse':
    finesse=finesse+1
elif skill1=='influence':
    influence=influence+1
elif skill1=='insight':
    insight=insight+1
elif skill1=='lore':
    lore=lore+1
elif skill1=='might':
    might=might+1
elif skill1=='naturecraft':
    naturecraft=naturecraft+1
elif skill1=='perception':
    perception=perception+1
elif skill1=='stealth':
    stealth=stealth+1
else:
    print('Invalid Syntax')
    exit()

skill2=input('What skill do you want to add the second point(you can add stats to a skill more then ones)').lower()
if skill2== 'arcana':
    arcana=arcana+1
elif skill2=='examination':
    examination=examination+1
elif skill2=='finesse':
    finesse=finesse+1
elif skill2=='influence':
    influence=influence+1
elif skill2=='insight':
    insight=insight+1
elif skill2=='lore':
    lore=lore+1
elif skill2=='might':
    might=might+1
elif skill2=='naturecraft':
    naturecraft=naturecraft+1
elif skill2=='perception':
    perception=perception+1
elif skill2=='stealth':
    stealth=stealth+1
else:
    print('Invalid Syntax')
    exit()

skill3=input('What skill do you want to add the third point(you can add stats to a skill more then ones)').lower()
if skill3== 'arcana':
    arcana=arcana+1
elif skill3=='examination':
    examination=examination+1
elif skill3=='finesse':
    finesse=finesse+1
elif skill3=='influence':
    influence=influence+1
elif skill3=='insight':
    insight=insight+1
elif skill3=='lore':
    lore=lore+1
elif skill3=='might':
    might=might+1
elif skill3=='naturecraft':
    naturecraft=naturecraft+1
elif skill3=='perception':
    perception=perception+1
elif skill3=='stealth':
    stealth=stealth+1
else:
    print('Invalid Syntax')
    exit()

skill4=input('What skill do you want to add the fourth point(you can add stats to a skill more then ones)').lower()
if skill4== 'arcana':
    arcana=arcana+1
elif skill4=='examination':
    examination=examination+1
elif skill4=='finesse':
    finesse=finesse+1
elif skill4=='influence':
    influence=influence+1
elif skill4=='insight':
    insight=insight+1
elif skill4=='lore':
    lore=lore+1
elif skill4=='might':
    might=might+1
elif skill4=='naturecraft':
    naturecraft=naturecraft+1
elif skill4=='perception':
    perception=perception+1
elif skill4=='stealth':
    stealth=stealth+1
else:
    print('Invalid Syntax')
    exit()

# some of the choses for class
if class_chose =='berserker':
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d20'
        else:
            hit_die='1d20'     
    else:
        if background_chose=='survivalist':
            hit_die='2d12'
        else:
            hit_die='1d12'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d12'
        else:
            hit_die='3d12'
    str_='+'
    dex_='='
    int_='-'
    wil_='='
    max_hp=20
    item1='Battleaxe'
    item2='Rations'
    item3='rope (50ft.)'
    item4=''
elif class_chose =='commander':
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d12'
        else:
            hit_die='1d12'
    else:
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d10'
        else:
            hit_die='3d10'
    dex_='-'
    int_='='
    wil_='='
    max_hp=17
    item1='Hand Axe'
    item2='4 Javelins'
    item3='Rusty mail'
    item4=''
elif class_chose =='hunter': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    else:
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d8'
        else:
            hit_die='3d8'
    str_='='
    dex_='+'
    int_='-'
    wil_='='
    max_hp=13
    item1='Shortbow'
    item2='Cheap Hides'
    item3='Dagger'
    item4='Hunting Trap'
elif class_chose =='mage': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    else:
        if background_chose=='survivalist':
            hit_die='2d6'
        else:
            hit_die='1d6'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d6'
        else:
            hit_die='3d6'
    str_='-'
    dex_='='
    int_='+'
    wil_='='
    max_hp=10
    item1="Adventurer's garb"
    item2='Staff'
    item3='Soap'
    item4=''
elif class_chose =='oathsworn': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d12'
        else:
            hit_die='1d12'
    else:
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d10'
        else:
            hit_die='3d10'
    str_='+'
    dex_='-'
    int_='='
    wil_='='
    max_hp=17
    item1='Mace'
    item2='Rusty Mail'
    item3='Wooden Buckler'
    item4='Manacles'
elif class_chose =='shadowmancer': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    else:
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d8'
        else:
            hit_die='3d8'
    str_='='
    dex_='='
    int_='+'
    wil_='-'
    max_hp=13
    item1="Adventurer's garb"
    item2='Sickle'
    item3='Shovel'
    item4=''
elif class_chose =='shepherd': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d12'
        else:
            hit_die='1d12'
    else:
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d10'
        else:
            hit_die='3d10'
    str_='='
    dex_='-'
    int_='='
    wil_='+'
    max_hp=17
    item1="Rusty Mail"
    item2='Mace'
    item3='Wooden Buckler'
    item4='Bell'
elif class_chose =='songweaver': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    else:
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
        if race_chose=='dwarf':
            if background_chose=='survivalist':
                hit_die='4d8'
            else:
                hit_die='3d8'
    str_='-'
    dex_='='
    int_='='
    wil_='+'
    max_hp=13
    item1="Adventurer's garb"
    item2='Instrument'
    item3='Miror'
    item4=''
elif class_chose =='stormshifter': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    else:
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d8'
        else:
            hit_die='3d8'
    str_='-'
    dex_='='
    int_='='
    wil_='+'
    max_hp=13
    item1="Cheap Hide"
    item2='Staff'
    item3='Strange Plant'
    item4=''
elif class_chose =='the cheat': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    else:
        if background_chose=='survivalist':
            hit_die='2d6'
        else:
            hit_die='1d6'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d6'
        else:
            hit_die='3d6'
    str_='='
    dex_='+'
    int_='='
    wil_='-'
    max_hp=10
    item1="2 Daggers"
    item2='Sling'
    item3='Cheap Hides'
    item4='Chalk'
elif class_chose =='zephyr': 
    if race_chose=='oozling':
        if background_chose=='survivalist':
            hit_die='2d10'
        else:
            hit_die='1d10'
    else:
        if background_chose=='survivalist':
            hit_die='2d8'
        else:
            hit_die='1d8'
    if race_chose=='dwarf':
        if background_chose=='survivalist':
            hit_die='4d8'
        else:
            hit_die='3d8'
    str_='='
    dex_='+'
    int_='-'
    wil_='='
    max_hp=13
    item1="Staff"
    item2='Staff'
    item3='Traveling Robes & Sandals'
    item4=''
else:
    print('Not a Class')
    exit()

# some of the choses for race
if race_chose == 'stoatling':
    size='Small'
    might = might+1
elif race_chose == 'orc':
    size='Medium'
elif race_chose == 'turtlefolk':
    size=input('Would you like to have your turtlefolk small or medium: ').capitalize()
    armor=armor+4
    speed=speed-2
elif race_chose == 'goblin':
    size='Small'
elif race_chose == 'gnome':
    size='Small'
    speed=speed-1
elif race_chose == 'birdfolk':
    size=input('Would you like to have your birdfolk small or medium: ').capitalize()
elif race_chose == 'changeling':
    size='medium'
    skill=input('What skill would you like to add a +2 to: ').lower()
    if skill=='might':
        might=might+2

    elif skill=='arcana':
        arcana=arcana+2
            
    elif skill=='examination':
        examination=examination+2

    elif skill=='finesse':
        finesse=finesse+2

    elif skill=='influence':
        influence=influence+2

    elif skill=='insight':
        insight=insight+2

    elif skill=='lore':
        lore=lore+2

    elif skill=='naturecraft':
        naturecraft=naturecraft+2

    elif skill=='perception':
        perception=perception+2

    elif skill=='stealth':
        stealth=stealth+2
        
    else:
        print('Invalid Sytax')
        exit()
elif race_chose == 'human':
    size='medium'
    initiative=initiative+1
    might=might+1    
    arcana=arcana+1
    examination=examination+1
    finesse=finesse+1
    influence=influence+1
    insight=insight+1
    lore=lore+1
    naturecraft=naturecraft+1
    perception=perception+1
    stealth=stealth+1
elif race_chose == 'wydling':
    size='Small'
elif race_chose == 'fiendkin':
    size='medium'
elif race_chose == 'dwarf':
    size='medium'
    max_wounds=max_wounds+1
    speed=speed-1
elif race_chose == 'beastfolk':
    size='medium'
elif race_chose == 'ratfolk':
    size='Small'
elif race_chose == 'bunbun':
    size='Small'
elif race_chose == 'halfling':
    size='Small'
    stealth=stealth+1
elif race_chose == 'elf':
    size='medium'
    speed=speed+1
elif race_chose == 'planarbeing':
    size='medium'
    max_wounds=max_wounds-2
elif race_chose == 'dryad':
    size=input('Would you like to have your dryad small or medium: ').capitalize()
elif race_chose == 'kobold':
    size='Small'
elif race_chose == 'half-giant':
    size='large'
    might=might+2
elif race_chose == 'oozeling':
    size=input('Would you like to have your oozeling small or medium: ').capitalize()
elif race_chose == 'crystalborn':
    size='medium'
elif race_chose == 'celestial':
    size='medium'
elif race_chose == 'dragonborn':
    size='medium'
    armor=armor+1
else:
    print('not a race')
    exit()
os.system('cls')



print('\n')
print('Here is all the abilities that were not able to put be on the character sheet.')
print('\n')

# Some of the choses for background
if background_chose =='taste for the finer things':
    print('Advantage on Influence checks with the upper class.')
elif background_chose=='(secretly) undead':
    print('You are immune to disease and do not need to eat, drink, or breathe.')
    print('Children, animals, and Celestials are uneasy in your presence; many will be horrified to discover your true nature.')
elif background_chose=='wily underdog':
    print('Reroll a failed STR-related roll and use another stat instead, 1/day.')
elif background_chose=='academy dropout':
    print('Learn any 1 Utility Spell.')
elif background_chose=='wild one':
    naturecraft=naturecraft+1
    print('While Field Resting, roll your Hit Dice with advantage while in the wild.')
elif background_chose=='survivalist':
    print('Advantage against poison saves.')
elif background_chose=='accidental acrobat':
    print('Whenever you fail a DEX-related roll you may roll again. If you still fail, the consequences are BAD.')
elif background_chose=='history buff':
    print('Advantage on all Lore checks related to knowledge about items, facts, or events that happened more than 100 years ago.')
elif background_chose=='home at sea':
    print('Recover twice as many Wounds and HP while resting on a ship or near water. Advantage on water-related skill checks.')
elif background_chose=='back out of retirement':
    max_wounds=max_wounds-1
    print('Talk with your GM, what made you come out of retirement? ')
    print('You may gain 1 Wound to use an ability or cast a spell as if you were 1 level higher.')
elif background_chose=='tradesman':
    print('Choose a profession')
    print('Checks you make related to that profession are made with advantage. You also retain special knowledge related to your profession.')
elif background_chose=="so dumb i'm smart sometimes":
    print('Reroll an INT-related skill check, 1/day. Reroll a failed INT save with advantage, 1/Safe Rest.')
elif background_chose=='haunted past':
    print('Advantage against fear.')
    print('Advantage on checks to know or obtain gossip for events that will soon happen or have happened less than 1 year ago.')
elif background_chose=='bumblewise':
    print('A result of 1 or less on any WIL-related roll counts as a natural 20.')
elif background_chose=='acrobat':
    print('Can be thrown by a larger ally, REALLY far. Half damage from falling and forced movement.')
elif background_chose=='fey touched':
    print('You take half damage from all magical effects, double from weapons made of metal')
elif background_chose=='made a bad choice':
    print('Start with 500 or 1000 extra gold, or an uncommon/rare magical item.  Gain an equally powerful curse or enemy who wants it back. If you choose this background, your GM may allow you to choose another.')
elif background_chose=='(former) con artist':
    print('You can forge most documents or mimic voices flawlessly.')
    print('You have a criminal contact in most major cities.')
    print('Your reputation often precedes you.')
elif background_chose=='at home underground':
    print('Dig twice as fast.')
    print("Safe resting locations underground always count as Lavish lodging for you. However you struggle to rest while it's raining.")
elif background_chose=="what? i've been around":
    print('roll a d20')
    print('1-5. They want you DEAD.')
    print('6-12. You owe them money.')
    print('13-19. They can be convinced to help you')
    print('20. They are your biggest fan/are madly in love with you.')
elif background_chose=='devoted prtector':
    print('choose one ally in the party')
    print('You can survive +3 max Wounds as long as they are nearby. However whenever they take a Wound, you do too.')
elif background_chose=='fearless':
    initiative=initiative+1
    armor=armor-1
    print('You are immune to the Frightened condition.')
elif background_chose=='raised by goblins':
    print('You speak Goblin natively.')
    print('You automatically notice and can avoid crudely made traps.')
    print('You have advantage to notice and disarm more sophisticated traps.')
else:
    print('Not a Background')
    exit()

# Class abilities
if class_chose =='berserker':
    print(f'Rage(1/turn): Action: Roll a Fury Die (1d4) and set it aside. Add it to every STR attack you make. You can have a max of {str__} Fury Dice; they are lost when your Rage ends.')
    print(f'That all you got: When you are attacked, you may expend 1 or more Fury Dice to reduce the damage taken by {str__+dex__} for each die spent.')
elif class_chose =='commander':
    print(f'Coordinated Strike!(1/round): Free action: you and an ally within 6 spaces both immediately make a weapon attack or cast a cantrip for free. You can do this {int__} times/Safe Rest.')
elif class_chose =='hunter': 
    print(f'Coordinated Strike!(1/round): Free action: you and an ally within 6 spaces both immediately make a weapon attack or cast a cantrip for free. You can do this {int__} times/Safe Rest.')
    print('Gain advantage on skill checks to find food and water in the wild.')
elif class_chose =='mage': 
    print('You know Fire, Ice, and Lightning cantrips.')
elif class_chose =='oathsworn': 
    print('Radiant Judgment: Whenever an enemy attacks you, if you have no Judgment Dice, roll your Judgment dice (2d6). On your next melee attack this encounter, if you hit, deal that much additional radiant damage. The dice are expended whether you hit or miss.')
    print('Lay on Hands: Gain a magical pool of healing power equal to 5 recharges on a Safe Rest. Action: Touch a target and spend any amount of remaining healing power to restore that many HP.')
elif class_chose =='shadowmancer': 
    print(f'Shadow Blast: (Necrotic cantrip) Action: (1/turn) Range: 8. Damage: 1d12+{int__}. High Levels: +1d12 damage every 5 levels.')
    print('Summon Shadows: (Necrotic cantrip) Action: Summon a shadow minion within Reach 1 (max of INT or LVL minions). Action: (1/turn) Command ALL of your minions to move 6 then attack (Reach 1, 1d12 each). High Levels: +1 Reach every 5 levels.')
elif class_chose =='shepherd': 
    print('You know Radiant and Necrotic cantrips.')
    print(f'Searing Light: ({wil__} times/Safe Rest) Action: Heal or Inflict grievous injuries: Heal WIL d8 HP to a Dying creature within Reach 6, OR Inflict WIL d8 radiant damage to an undead or Bloodied enemy within Reach 6.')
elif class_chose =='songweaver': 
    print(f'Wind Spellcasting: You know cantrips from the Wind school and 1 other school of your choice. You also know the cantrip Vicious Mockery: (Wind cantrip) Action: Range: 12. Damage: 1d4+{int__} psychic (ignoring armor). On hit: the target is Taunted during their next turn. High Levels: +2 damage every 5 levels.')
    print(f"Songweaver's Inspiration: (2x{wil__} times/Safe Rest) Free Reaction: Allow an ally to reroll a single die related to an attack or save (must keep either result).")
elif class_chose =='stormshifter': 
    print('You know cantrips from the Lightning and Wind schools.')
    print(f'Beastshift: Action: You can transform into a harmless beast (squirrel, pigeon, etc.). While transformed, you can speak with animals. This form lasts until you drop to 0 HP, cast a spell, or if you end it on your turn for free. You have {dex__} Beastshift charges; they reset on a Safe Rest.')
elif class_chose =='the cheat': 
    print('Sneak Attack: (1/turn) When you crit, deal +1d6 damage.')
    print('Vicious Opportunist: (1/turn) When you hit a Distracted target with a melee attack, you may change the Primary Die roll to whatever you like (changing it to the max value counts as a crit). A target is Distracted if it is adjacent to or Taunted by an ally, or if it cannot see you.')
elif class_chose =='zephyr': 
    armor=armor+dex__+str__ 
    print(f'Swift Fists Your unarmed strikes are not subject to disadvantage imposed by Rushed Attacks, and their damage is 1d4+{str__}.')
# Race abilities
if race_chose == 'stoatling':
    print('Whenever you make a single-target attack against a creature larger than you, roll 1 additional d6 for each size category it is larger. They do the same.')
elif race_chose == 'orc':
    print('When you would drop to 0 HP, you may set your HP to LVL instead, 1/Safe Rest.') 
    if int__>=0:
        print('You know Goblin.')
    else:
        print('You are not smart enough to know goblin.') 
elif race_chose == 'goblin':
    print('Can move 2 spaces for free after you become the target of an attack or negative effect')
    if int__>=0:
        print('You know Goblin.')
    else:
        print('You are not smart enough to know goblin.')
elif race_chose == 'gnome':
    print('Allow an ally within Reach 6 to reroll any single die, resets when healed to your max HP.')
    if int__>=0:
        print('You know Dwarvish.')
    else:
        print('You are not smart enough to know Dwarvish.')
elif race_chose == 'birdfolk':
    print('You have a fly Speed as long as you are wearing armor no heavier than Leather. Crits against you are Vicious (the attacker rolls 1 additional die). Forced movement moves you twice as far.')
elif race_chose == 'changeling':
    print('You may take on the appearance of any ancestry')
    print('You may place your 2 shifting skill points into any 1 skill. 1/day.')
elif race_chose == 'wydling':
    print('Whenever you or a willing ally within Reach 6 casts a tiered spell, you may allow them to roll on the Chaos Table. 1/encounter.')
elif race_chose == 'fiendkin':
    print('1 of your neutral saves is advantaged instead.')
    if int__>=0:
        print('You know infernal.')
    else:
        print('You are not smart enough to know infernal.')
elif race_chose == 'dwarf':
    if int__>=0:
        print('You know Dwarvish.')
    else:
        print('You are not smart enough to know Dwarvish.')
elif race_chose == 'beastfolk':
    print('When you move at least 4 spaces, you can push a creature in your path. Medium: 1 space; Small/Tiny: up to 2 spaces. 1/turn.')
elif race_chose == 'ratfolk':
    print('Gain +2 armor if you moved on your last turn.')
elif race_chose == 'bunbun':
    print('Before Interposing or after Defending (after damage), hop up to your Speed in any direction for free, 1/encounter.')
elif race_chose == 'halfling':
    print('If you fail a save, you can succeed instead, 1/Safe Rest.')
elif race_chose == 'elf':
    print('Advantage on Initiative')
    if int__>=0:
        print('You know elvish.')
    else:
        print('You are not smart enough to know elvish.')
elif race_chose == 'planarbeing':
    print('Whenever you Defend, you can gain 1 Wound to temporarily phase out of the material plane and ignore the damage.')
elif race_chose == 'dryad':
    print('Whenever an enemy causes you one or more Wounds, you excrete soporific spores: all adjacent enemies are Dazed.')
    if int__>=0:
        print('You know elvish.')
    else:
        print('You are not smart enough to know elvish.')
elif race_chose == 'kobold':
    print('Force an enemy to reroll a non-critical attack against you, 1/encounter.')
    print('+3 to Influence friendly characters.')
    print('Advantage on skill checks related to dragons.')
    if int__>=0:
        print('You know draconic.')
    else:
        print('You are not smart enough to know draconic.')
elif race_chose == 'half-giant':
    print('Force an enemy to reroll a crit against you, 1/encounter.')
    if int__>=0:
        print('You know Dwarvish.')
    else:
        print('You are not smart enough to know Dwarvish.')
elif race_chose == 'oozeling':
    print('Hit Dice always heal for the maximum amount. Magical healing always heals you for the minimum amount.')
elif race_chose == 'crystalborn':
    print(f'When you Defend, gain KEY armor and deal KEY damage back to the attacker. 1/encounter.')
elif race_chose == 'celestial':
    print('Your disadvantaged save is Neutral instead. ')
    if int__>=0:
        print('You know celestial.')
    else:
        print('You are not smart enough to know celestial.')
elif race_chose == 'dragonborn':
    print(' When you attack: deal an additional LVL+KEY damage (ignoring armor) divided as you choose among any of your targets; recharges whenever you Safe Rest or gain a Wound. ')
    if int__>=0:
        print('You know draconic.')
    else:
        print('You are not smart enough to know draconic.')
strength=str(str__)
Dexterity=str(dex__)
Intelligence=str(int__)
Will=str(wil__)
arcana=str(arcana)
examination=str(examination)
finesse=str(finesse)
influence=str(influence)
insight=str(insight)
lore=str(lore)
might=str(might)
naturecraft=str(naturecraft)
perception=str(perception)
stealth=str(stealth)
initiative=str(initiative)
speed=str(speed)
armor=str(armor)
max_hp=str(max_hp)
max_wounds=str(max_wounds)

character_sheet= Image.open('nimble program/nimblesheet.png')
font1 = ImageFont.truetype('arial',30)
draw= ImageDraw.Draw(character_sheet)
draw.text((613,127),race_chose,font=font1,fill=(0,0,0),) # Character Ancestry
draw.text((27,197),class_chose,font=font1,fill=(0,0,0),) # Character Class
draw.text((295,197),'1',font=font1,fill=(0,0,0),) # Character Level
draw.text((372,197),size,font=font1,fill=(0,0,0),) # Character Size
draw.text((38,347),strength,font=font1,fill=(0,0,0),) # Character Strength
draw.text((38,457),Dexterity,font=font1,fill=(0,0,0),) # Character Dexterity
draw.text((38,574),Intelligence,font=font1,fill=(0,0,0),) # Character Intelligence
draw.text((38,684),Will,font=font1,fill=(0,0,0),) # Character Will
draw.text((137,326),max_hp,font=font1,fill=(0,0,0),) # Character Min HP
draw.text((225,326),max_hp,font=font1,fill=(0,0,0),) # Character Max HP
draw.text((187,402),'0',font=font1,fill=(0,0,0),) # Character Temp HP
draw.text((137,477),'0',font=font1,fill=(0,0,0),) # Character Min Wounds
draw.text((225,477),max_wounds,font=font1,fill=(0,0,0),) # Charater Max Wounds
draw.text((187,552),armor,font=font1,fill=(0,0,0),) # Character Armor
draw.text((187,629),initiative,font=font1,fill=(0,0,0),) # Character Initiative
draw.text((187,701),speed,font=font1,fill=(0,0,0),) # Character Speed
draw.text((340,349),arcana,font=font1,fill=(0,0,0),) # Character arcana
draw.text((483,349),examination,font=font1,fill=(0,0,0),) # Character Examination
draw.text((483,523),lore,font=font1,fill=(0,0,0),) # Character Lore
draw.text((340,436),finesse,font=font1,fill=(0,0,0),) # Character finesse
draw.text((483,696),stealth,font=font1,fill=(0,0,0),) # Character Stealth
draw.text((483,436),influence,font=font1,fill=(0,0,0),) # Character Influence
draw.text((340,610),might,font=font1,fill=(0,0,0),) # Character might
draw.text((483,610),naturecraft,font=font1,fill=(0,0,0),) # Character Naturecraft
draw.text((340,696),perception,font=font1,fill=(0,0,0),) # Character Perception
draw.text((340,523),insight,font=font1,fill=(0,0,0),) # Charater insight
character_sheet.save('nimble program/charater sheet.png')

character_sheet= Image.open("nimble program/charater sheet.png")
font1 = ImageFont.truetype('arial',20)
draw= ImageDraw.Draw(character_sheet)
draw.text((675,806),hit_die,font=font1,fill=(0,0,0),) # Charater hit dice
draw.text((620,326),item1,font=font1,fill=(0,0,0),) # Charater item 1
draw.text((620,353),item2,font=font1,fill=(0,0,0),) # Charater item 2
draw.text((620,381),item3,font=font1,fill=(0,0,0),) # Charater item 3
draw.text((620,408),item4,font=font1,fill=(0,0,0),) # Charater item 4
# Str
if str_ == '+': # str advantage or disabvantage
    draw.text((46,329),'▲',font=font1,fill=(0,0,0),)
elif str_ == '-':
    draw.text((46,385),'▼',font=font1,fill=(0,0,0),)
elif str_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)
# Dex
if dex_ == '+': # dex advantage or disadvantage
    draw.text((46,440),'▲',font=font1,fill=(0,0,0),)
elif dex_ == '-':
    draw.text((46,496),'▼',font=font1,fill=(0,0,0),)
elif dex_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)
#Int
if int_ == '+': # int advantage or disadvantage
    draw.text((46,552),'▲',font=font1,fill=(0,0,0),)
elif int_ == '-':
    draw.text((46,607),'▼',font=font1,fill=(0,0,0),)
elif int_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)
# Wil
if wil_ == '+': # will advantage or disadvange
    draw.text((46,663),'▲',font=font1,fill=(0,0,0),)
elif wil_ == '-':
    draw.text((46,717),'▼',font=font1,fill=(0,0,0),)
elif wil_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)
character_sheet.save('nimble program/charater sheet.png')
# Background size
character_sheet= Image.open("nimble program/charater sheet.png")
draw= ImageDraw.Draw(character_sheet)
if background_chose=='taste for the finer things':
    font1 = ImageFont.truetype('arial',20)
if background_chose=='(secretly) undead':
    font1 = ImageFont.truetype('arial',25)
if background_chose=='wily underdog':
    font1 = ImageFont.truetype('arial',30)
if background_chose=='academy dropout':
    font1 = ImageFont.truetype('arial',25)
if background_chose=='wild one':
    font1 = ImageFont.truetype('arial',30)
if background_chose=='survivalist':
    font1 = ImageFont.truetype('arial',30)
if background_chose=='accidental acrobat':
    font1 = ImageFont.truetype('arial',20)
if background_chose=='history buff':
    font1 = ImageFont.truetype('arial',30)
if background_chose=='home at sea':
    font1 = ImageFont.truetype('arial',30)
if background_chose=='back out of retirement':
    font1 = ImageFont.truetype('arial',20)
if background_chose=='tradesman':
    font1 = ImageFont.truetype('arial',30)
if background_chose=="so dumb I'm smart sometimes":
    font1 = ImageFont.truetype('arial',16)
if background_chose=="haunted past":
    font1 = ImageFont.truetype('arial',30)
if background_chose=="bumblewise":
    font1 = ImageFont.truetype('arial',30)
if background_chose=="acrobat":
    font1 = ImageFont.truetype('arial',30)
if background_chose=="fey touched":
    font1 = ImageFont.truetype('arial',30)
if background_chose=="made a bad choice":
    font1 = ImageFont.truetype('arial',25)
if background_chose=="(former) con artist":
    font1 = ImageFont.truetype('arial',25)
if background_chose=="at home underground":
    font1 = ImageFont.truetype('arial',20)
if background_chose=="what? i've been around":
    font1 = ImageFont.truetype('arial',20)
if background_chose=="devoted protector":
    font1 = ImageFont.truetype('arial',25)
if background_chose=="fearless":
    font1 = ImageFont.truetype('arial',30)
if background_chose=="raised by goblins":
    font1 = ImageFont.truetype('arial',25)
draw.text((613,197),background_chose,font=font1,fill=(0,0,0),) # Character Background
character_sheet.save('nimble program/charater sheet.png')
# Name Count
character_sheet= Image.open("nimble program/charater sheet.png")
draw= ImageDraw.Draw(character_sheet)
if name_count==22:
    font1 = ImageFont.truetype('arial',16)
if name_count==21:
    font1 = ImageFont.truetype('arial',16)
if name_count==20:
    font1 = ImageFont.truetype('arial',17)
if name_count==19:
    font1 = ImageFont.truetype('arial',18)
if name_count==18:
    font1 = ImageFont.truetype('arial',19)
if name_count==17:
    font1 = ImageFont.truetype('arial',20)
if name_count==16:
    font1 = ImageFont.truetype('arial',21)
if name_count==15:
    font1 = ImageFont.truetype('arial',23)
if name_count==14:
    font1 = ImageFont.truetype('arial',24)
if name_count==13:
    font1 = ImageFont.truetype('arial',26)
if name_count==12:
    font1 = ImageFont.truetype('arial',29)
if name_count<=11:
    font1 = ImageFont.truetype('arial',30)
draw.text((25,127),name,font=font1,fill=(0,0,0),) # Character name
# Nickname Count
if nickname_count==22-13:
    if nickname_count==22:
        font1 = ImageFont.truetype('arial',12)
    if nickname_count==21:
        font1 = ImageFont.truetype('arial',12)
    if nickname_count==20:
        font1 = ImageFont.truetype('arial',13)
    if nickname_count==19:
        font1 = ImageFont.truetype('arial',13)
    if nickname_count==18:
        font1 = ImageFont.truetype('arial',14)
    if nickname_count==17:
        font1 = ImageFont.truetype('arial',15)
    if nickname_count==16:
        font1 = ImageFont.truetype('arial',16)
    if nickname_count==15:
        font1 = ImageFont.truetype('arial',17)
    if nickname_count==14:
        font1 = ImageFont.truetype('arial',19)
    if nickname_count==13:
        font=ImageFont.truetype('arial',20)
    draw.text((375,140),nickname,font=font1,fill=(0,0,0),) # Character nickname
elif nickname_count==12-10:
    if nickname_count==12:
        font1 = ImageFont.truetype('arial',22)
    if nickname_count==11:
        font1 = ImageFont.truetype('arial',24)
    if nickname_count==10:
        font1 = ImageFont.truetype('arial',26)
        draw.text((374,135),nickname,font=font1,fill=(0,0,0),) # Character nickname   \
else:
    if nickname_count<=9:
        font1 = ImageFont.truetype('arial',30)    
    draw.text((374,130),nickname,font=font1,fill=(0,0,0),) # Character nickname
    
character_sheet.show()
character_sheet.save('nimble program/charater sheet.png')