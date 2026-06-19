from logger import lg

def add(a,b):
    lg.debug('Addition is executing  by add()')
    return  a+b
lg.debug('add() is called for execution')
c=add(10,15)

lg.debug(f'add() executed and giving output.')
print(c)