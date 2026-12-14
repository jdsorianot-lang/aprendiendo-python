def mcd1(a,b):
        if b==0:
                return abs(a)
        return mcd1(b,a%b)
def mcm1(a,b):
        return abs(a)//(mcd1 (a,b))*abs(b)
print(mcm1(20,3), mcd1(20,3))

