spisok = []
with open ("goodHeart.txt", "r") as file:
    points = []
    for i in file:
        pos = i.replace(" ",'').replace("(", '').replace(")", '').replace('\n', '')
        spisok.append(pos)
with open ("sp.txt", "+a") as file:
    file.write("--".join(spisok))