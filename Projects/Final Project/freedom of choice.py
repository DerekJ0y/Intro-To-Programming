from PIL import Image  # needs pillow to work
from PIL import ImageDraw
from PIL import ImageFont # https://youtu.be/0T_dF7QwOfU?si=ksOAIwwgc1FsgLxd used to find out how to write on an image

races = {'goblin':'Move 2 spaces free after becoming target of attack or negative effect (after damage, ignoring difficult terrain)', 'elf': 'nimble'}
classes = {'Berserker':{'Hit die': '1d12', 'starting hp': '20', 'Key stats': ''}},
backgrounds= {}
stats= {}
def race_option():
    for race in races.keys():
        print(race)

def class_option():
    for Class in classes.keys():
        print(Class)

def background_option():
    for background in backgrounds.keys():
        print(background)
def stat_option():
    for stat in stats.keys():
        print(stat)


print('This program is used to create a playable level one class for the TTRPG Nimble.')

print('First we are going to have you choose a race for your character to be. There are 20 races also known as ancestries.' ) # Race chose
print('Your race options are: ')
race_option()
choose =input('Would you like to see the descriptions of the races or would you like to choose the race (bio or choose): ').lower()
if choose =='bio':
    race= input('What race would you like to see the description of (name of the race or end): ').lower()
    while race != 'end':
        print(races[race])
        race= input('What race would you like to see the description of (name of the race or end): ').lower()

elif choose == 'choose':
    race_chose= input('What race would you like to choose: ').lower()

print('Seacond we are going to have you choose a class for your character to be. There are 12 classes' ) # Class chose
print('Your class options are: ')
class_option()
choose =input('Would you like to see the descriptions of the classes or would you like to choose the class (bio or choose): ').lower()
if choose =='bio':
    Class= input('What class would you like to see the description of (name of the class or end): ').lower()
    while Class != 'end':
        print(classes[Class])
        Class= input('What class would you like to see the description of (name of the class or end): ').lower()
 
elif choose == 'choose':
    class_chose= input('What class would you like to choose: ').lower()


print('Third we are going to have you choose a background for your character to be. There are 24 backgrounds' ) # Background chose
print('Your background options are: ')
background_option()
choose =input('Would you like to see the descriptions of the backgrounds or would you like to choose the background (bio or choose): ').lower()

if choose =='bio':
    background= input('What background would you like to see the description of (name of the background or end): ').lower()
    while background != 'end':
        print(backgrounds[background])
        Class= input('What background would you like to see the description of (name of the background or end): ').lower()

elif choose == 'choose':
    class_chose= input('What background would you like to choose: ').lower()
else:
    print('Invalid Syntax')
        

# character_sheet= Image.open('Projects/Final Project/nimblesheet.png')
# font1 = ImageFont.truetype('arial',35)
# draw= ImageDraw.Draw(character_sheet)
# # Name= input( 'what would you like the name of the character to be: ')
# draw.text((25,127),'it worked',font=font1,fill=(0,0,0),) # Character name
# draw.text((372,127),'it worked',font=font1,fill=(0,0,0),) # Character nickname
# draw.text((613,127),'it worked',font=font1,fill=(0,0,0),) # Character Ancestry
# draw.text((27,197),'it worked',font=font1,fill=(0,0,0),) # Character Class
# draw.text((295,197),'1',font=font1,fill=(0,0,0),) # Character Level
# draw.text((372,197),'it worked',font=font1,fill=(0,0,0),) # Character Size
# draw.text((613,197),'it worked',font=font1,fill=(0,0,0),) # Character Background
# draw.text((137,326),'20',font=font1,fill=(0,0,0),) # Character Min HP
# draw.text((225,326),'20',font=font1,fill=(0,0,0),) # Character Max HP
# draw.text((187,402),'4',font=font1,fill=(0,0,0),) # Character Temp HP
# draw.text((137,477),'0',font=font1,fill=(0,0,0),) # Character Min Wounds
# draw.text((225,477),'1',font=font1,fill=(0,0,0),) # Charater Max Wounds
# draw.text((187,552),'4',font=font1,fill=(0,0,0),) # Character Armor
# draw.text((187,629),'6',font=font1,fill=(0,0,0),) # Character Initiative
# draw.text((187,701),'1',font=font1,fill=(0,0,0),) # Character Speed
# draw.text((345,352),'1',font=font1,fill=(0,0,0),) # Character arcana
# draw.text((490,352),'2',font=font1,fill=(0,0,0),) # Character Examination
# draw.text((490,525),'6',font=font1,fill=(0,0,0),) # Character Lore
# draw.text((345,439),'3',font=font1,fill=(0,0,0),) # Character finesse
# draw.text((490,700),'9',font=font1,fill=(0,0,0),) # Character Stealth
# draw.text((490,439),'4',font=font1,fill=(0,0,0),) # Character Influence
# draw.text((345,613),'7',font=font1,fill=(0,0,0),) # Character Insight
# draw.text((490,613),'8',font=font1,fill=(0,0,0),) # Character Naturecraft
# draw.text((345,700),'9',font=font1,fill=(0,0,0),) # Character Perception
# draw.text((345,520),'1',font=font1,fill=(0,0,0),) # Charater Might
# character_sheet.save('Projects/Final Project/charater sheet.png')

# character_sheet= Image.open("Projects/Final Project/charater sheet.png")
# font1 = ImageFont.truetype('arial',20)
# draw= ImageDraw.Draw(character_sheet)
# str_= '+'
# if str_ == '+':
#     draw.text((42,332),'▲',font=font1,fill=(0,0,0),)
# elif str_ == '-':
#     draw.text((42,390),'▼',font=font1,fill=(0,0,0),)
# elif str_ == '=':  
#     draw.text((42,723),'',font=font1,fill=(0,0,0),)

# dex_='+'
# if dex_ == '+':
#     draw.text((42,443),'▲',font=font1,fill=(0,0,0),)
# elif dex_ == '-':
#     draw.text((42,501),'▼',font=font1,fill=(0,0,0),)
# elif dex_ == '=':  
#     draw.text((42,723),'',font=font1,fill=(0,0,0),)

# int_='-'
# if int_ == '+':
#     draw.text((42,554),'▲',font=font1,fill=(0,0,0),)
# elif int_ == '-':
#     draw.text((42,612),'▼',font=font1,fill=(0,0,0),)
# elif int_ == '=':  
#     draw.text((42,723),'',font=font1,fill=(0,0,0),)

# wis_='-'
# if wis_ == '+':
#     draw.text((42,665),'▲',font=font1,fill=(0,0,0),)
# elif wis_ == '-':
#     draw.text((42,723),'▼',font=font1,fill=(0,0,0),)
# elif wis_ == '=':  
#     draw.text((42,723),'',font=font1,fill=(0,0,0),)
# character_sheet.show()   
# character_sheet.save('Projects/Final Project/charater sheet.png')
# https://youtu.be/0T_dF7QwOfU?si=ksOAIwwgc1FsgLxd other part of writing on an image