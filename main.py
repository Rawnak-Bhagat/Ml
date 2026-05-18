import math
def p_range(u,angle):
    a = angle * math.pi/180
    r = (u**2*math.sin(2*a))/10
    return math.ceil(r)

for i in range(0,91):
    f = open('record.txt','a')
    r = f'Record {i} :- {p_range(20,i)} '  
    f.writelines(r)
f.close()


