def dict_converter(key,value):
    dicts = {}
    val = 0
    for x in key:
        dicts[x] = value[val]
        val +=1
    return dicts
