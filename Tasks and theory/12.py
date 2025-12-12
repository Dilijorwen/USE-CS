print("Задача №1")
for x in range(30):
    for y in range(30):
        for z in range(30):
            s = '0' + x*'1' + y*'2' + z*'3' +'0'
            while '00' not in s:
                s = s.replace('01','220',1)
                s = s.replace('02','1013', 1)
                s = s.replace('03','120', 1)
            if s.count('1')==13 and s.count('2') == 18:
                print(x+y+z+2)


