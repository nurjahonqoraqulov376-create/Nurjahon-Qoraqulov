db = {
    'a':3,
    'b':4
}
try:
    print(db['c'])
except (KeyError,ValueError,SyntaxError)as e:
    print(e)