from PIL import Image  # needs pillow to work
from PIL import ImageDraw
from PIL import ImageFont # https://youtu.be/0T_dF7QwOfU?si=ksOAIwwgc1FsgLxd used to find out how to write on an image

character_sheet= Image.open("C:/Users/derrk/Desktop/School work/Intro-To-Programming/Projects/Final Project/nimblesheet.png")
font1 = ImageFont.truetype("arial",35)
draw= ImageDraw.Draw(character_sheet)
# Name= input( 'what would you like the name of the character to be: ')
draw.text((25,127),'it worked',font=font1,fill=(0,0,0),) # Character name
draw.text((372,127),'it worked',font=font1,fill=(0,0,0),) # Character nickname
draw.text((613,127),'it worked',font=font1,fill=(0,0,0),) # Character Ancestry
draw.text((27,197),'it worked',font=font1,fill=(0,0,0),) # Character Class
draw.text((295,197),'3',font=font1,fill=(0,0,0),) # Character Level
draw.text((372,197),'it worked',font=font1,fill=(0,0,0),) # Character Size
draw.text((613,197),'it worked',font=font1,fill=(0,0,0),) # Character Background
draw.text((137,326),'20',font=font1,fill=(0,0,0),) # Character Min HP
draw.text((225,326),'20',font=font1,fill=(0,0,0),) # Character Max HP
draw.text((187,402),'4',font=font1,fill=(0,0,0),) # Character Temp HP
draw.text((137,477),'0',font=font1,fill=(0,0,0),) # Character Min Wounds
draw.text((225,477),'1',font=font1,fill=(0,0,0),) # Charater Max Wounds
draw.text((187,552),'4',font=font1,fill=(0,0,0),) # Character Armor
draw.text((187,629),'6',font=font1,fill=(0,0,0),) # Character Initiative
draw.text((187,701),'1',font=font1,fill=(0,0,0),) # Character Speed
draw.text((345,352),'1',font=font1,fill=(0,0,0),) # Character arcana
draw.text((490,352),'2',font=font1,fill=(0,0,0),) # Character Examination
draw.text((490,525),'6',font=font1,fill=(0,0,0),) # Character Lore
draw.text((345,439),'3',font=font1,fill=(0,0,0),) # Character finesse
draw.text((490,700),'9',font=font1,fill=(0,0,0),) # Character Stealth
draw.text((490,439),'4',font=font1,fill=(0,0,0),) # Character Influence
draw.text((345,613),'7',font=font1,fill=(0,0,0),) # Character Insight
draw.text((490,613),'8',font=font1,fill=(0,0,0),) # Character Naturecraft
draw.text((345,700),'9',font=font1,fill=(0,0,0),) # Character Perception
draw.text((345,520),'1',font=font1,fill=(0,0,0),) # Charater Might
character_sheet.save(f"C:/Users/derrk/Desktop/School work/Intro-To-Programming/Projects/Final Project/charater sheet.png")

character_sheet= Image.open("C:/Users/derrk/Desktop/School work/Intro-To-Programming/Projects/Final Project/charater sheet.png")
font1 = ImageFont.truetype("arial",20)
draw= ImageDraw.Draw(character_sheet)
str_= '+'
if str_ == '+':
    draw.text((42,332),'▲',font=font1,fill=(0,0,0),)
elif str_ == '-':
    draw.text((42,390),'▼',font=font1,fill=(0,0,0),)
elif str_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)

dex_='+'
if dex_ == '+':
    draw.text((42,443),'▲',font=font1,fill=(0,0,0),)
elif dex_ == '-':
    draw.text((42,501),'▼',font=font1,fill=(0,0,0),)
elif dex_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)

int_='+'
if int_ == '+':
    draw.text((42,554),'▲',font=font1,fill=(0,0,0),)
elif int_ == '-':
    draw.text((42,612),'▼',font=font1,fill=(0,0,0),)
elif int_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)

wis_='+'
if wis_ == '+':
    draw.text((42,665),'▲',font=font1,fill=(0,0,0),)
elif wis_ == '-':
    draw.text((42,723),'▼',font=font1,fill=(0,0,0),)
elif wis_ == '=':  
    draw.text((42,723),'',font=font1,fill=(0,0,0),)
character_sheet.show()   
character_sheet.save(f"C:/Users/derrk/Desktop/School work/Intro-To-Programming/Projects/Final Project/charater sheet.png")
# https://youtu.be/0T_dF7QwOfU?si=ksOAIwwgc1FsgLxd other part of writing on an image