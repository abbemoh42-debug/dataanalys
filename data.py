def multiplyListItems():
    newList = createPriceList()
    sum = 0
    for enEnskildVariabel in newList:
        sum = sum * enEnskildVariabel
    return sum

def createPriceList():
    prices = [12,19,200, 83, 2]
    return prices
