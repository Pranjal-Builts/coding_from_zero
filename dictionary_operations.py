product = {
    "kurtis" : 20,
    "sarees" : 15,
    "leggings" : 30,
    "tops" : 25
}
print(product)
product.update({"jeans" : 10})
product.update({"kurtis" : 25})
product.pop("tops")
print("updated dictionary :",product)
total = sum(product.values())
print("total product: ",total)
print("maxmium highest stock: ", max(product.values()))
print("minimum lowest stock: ", min(product.values()))
print("sarees stock: ",product.get("sarees"))
print("jeans stock: ",product.get("jeans"))
print("shirt stock: ",product.get("shirt"))

product["shirts"] = 12
product["dresses"] = 18
print(product.keys())
print(product.values())
print(product.items())
product.pop("dresses")
product.update({"dupattas" : 20})
print(product)
print("total product: ",sum(product.values()))
product_stock = {
    "kurti" :20,
    "jeans" :10
}
newstock = product_stock.copy()
print(newstock)

s = dict.fromkeys(product_stock , 5)
print(s)

product_stock.setdefault("saree" , 15)
print(product_stock)

