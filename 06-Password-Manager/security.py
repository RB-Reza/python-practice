import random as rd

def generate__code():
    code=str(rd.randint(1000,9999))
    return code

def check__password(password):
    if len(password)!=4:
        return False
    elif not password.isdigit():
        return False
    else:
        return True

if __name__=='__main__':
    print(generate__code())
     
