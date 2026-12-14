def mcd(a,b):  
        while b != 0 :
                a, b = b, a%b
        return abs(a)
def mcm(a,b):
        return abs(a)//(mcd (a,b))*abs(b)
print(mcm(20,3), mcd(20,3))

