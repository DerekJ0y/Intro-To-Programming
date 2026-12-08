from PIL import Image  # needs pillow to work
from PIL import ImageDraw
from PIL import ImageFont
nickname='MMMMMMMM'

character_sheet= Image.open('nimble program/nimblesheet.png')
draw= ImageDraw.Draw(character_sheet)
nickname_count=len(nickname)
if nickname_count==8:
    font1 = ImageFont.truetype('arial',30)
    
draw.text((374,130),nickname,font=font1,fill=(0,0,0),) # Character nickname

character_sheet.show()   
character_sheet.save('nimble program/charater sheet.png')