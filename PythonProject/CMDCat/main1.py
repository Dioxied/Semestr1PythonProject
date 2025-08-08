import os
from time import sleep

def animation(frams:str):

    FPS = 0.5   # the speed of frames

    frams = frams.split("split")
    while True:
      # looping through all the frames
      for fr in frams :
          os.system("cls")
          print(fr)
          sleep(FPS)

cat = r"""
     /\__/\
    /`    '\   
  === -  - ===                  /\_____/\                          _ |\_
    \  --  /                   /  -   -  \                         \` ..\
   /        \                 ( ==  ^  == )                   __,.-" =__Y=
  /          \                 )         (                  ."        )
 |            |               (           )           _    /   ,    \/\_
  \  ||  ||  /               ( (  )   (  ) )          ))___|    )_-\ \_-`
   \_oo__oo_/#######o       (__(__)___(__)__)         `-----'`-----` `--`
split    
     /\__/\   
    /`    '\
  === 0  0 ===                  /\_____/\                          _ |\_
    \  --  /                   /  o   o  \                         \` ..\
   /        \        o        ( ==  ^  == )                   __,.-" =__Y=
  /          \      #          )    *    (                  ."        )
 |            |   ##          (           )           _    /   ,    \/\_
  \  ||  ||  / ##            ( (  )   (  ) )         ((____|    )_-\ \_-`
   \_oo__oo_/##             (__(__)___(__)__)         `-----'`-----` `--`
"""
animation(cat)