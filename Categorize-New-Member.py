def open_or_senior(data):
    res = []
    for age, weight in data:
        if age >=55 and weight >7:
            res.append("Senior")
        else:
            res.append("Open")    
    return res