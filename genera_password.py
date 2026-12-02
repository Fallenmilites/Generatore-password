import random

def generaPW() :
    c_min = int(input("Quanti caratteri minimi sono richiesti?  "))
    c_max = int(input("Quanti caratteri massimi sono richiesti?  "))
    c_special = ["!", "@", "#","$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "="]
    c_num = ["1","2","3","4","5","6","7","8","9","0"]
    c_lett_up = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    c_lett_down = [x.lower() for x in c_lett_up]
# ^^ Dizionario ^^

    pw = []
    password = ""
    c = 0
    while c < c_min/2 :
        pw = pw + [random.choice(c_lett_up)]
        c = c + 1
    while c < c_max - 5 :
        pw = pw + [random.choice(c_lett_down)]
        c = c + 1 
    while c < c_max - 1 :
        pw = pw + [random.choice(c_num)]
        c = c + 1
        if c == c_max - 2 :
            pw = pw + [random.choice(c_special)]
            c = c + 1
    # ^^ scelta caratteri password ^^

    for c in pw:
        password = password + str(c)
    # ^^ composizione in stringa di password

    print(password)

generaPW()