#Password Chekker
# syarat : 
"""
1. Panjang password minimal 8 (+1)
2. Panjang diatas 12 (+1)
3. Huruf kecil (+1)
4. Huruf besar (+1)
5. Angka (+1)
6. Simbol (+1)
"""

"""
point : 
point < 3 = weak
point 3 - 4 = Medium
point > 4 = Strong
"""

from Chekker import check

paswd = input("Masukkan Password yang ingin anda buat :")
check.checkPassword(paswd)


