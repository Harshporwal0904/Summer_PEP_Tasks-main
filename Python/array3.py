def CaesarCipher(str,shift):
    newStr=""
    for i in range(len(str)):
        if(str[i].isupper()):
            newStr += str[i]+shift
        else:
            newStr+=str[i]+shift
        
