import string
speChar = set(string.punctuation)

def checkPassword(paswd):
    point = 0
    if(not paswd):
        print("Your Passowrd is empty")

    else:
    # Panjang sama atau lebih dari 8
        if(len(paswd) >= 8):
            point += 1

        else:
            print(" - Passowrd Anda kurang dari 8 karakter")

    # Panjang diatas 12
        if(len(paswd)>12):
            point +=1

        else:
            print(" - Passowrd Anda kurang dari 12 karakter")

        a = True
        b = True
        c = True
        d = True
        for i in paswd:
            # Kalau ada huruf kecil
            if(i.islower() and a == True):
                point+=1
                a = False

            # Kalau ada huruf besar
            if(i.isupper() and b == True):
                point += 1
                b = False
            
            # Kalau ada Special Character
            if(c == True and i in speChar):
                point += 1
                c = False

            # Kalau ada huruf angka
            if( d == True and i.isdigit() == True):
                point += 1
                d = False


        if(point<3):
            print("WEAK : Password anda sangat lemah")

        elif(point<=4):
            print("MEDIUM : Password anda kurang kuat")

        elif(point>4):
            print("STRONG : Password and cukup kuat")