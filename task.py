import requests,json,csv,mysql.connector,pymongo
#extract
fp1=open("cart.json",'w')
fp2=open('cart.csv','w',newline="")
cart_resp=requests.get("https://dummyjson.com/carts")
cart_data=cart_resp.json()
carts=cart_data['carts']
#transform JSON,CSV
cart_json=[]
cart_csv=[]
print(carts)

for cart in carts:
        cart_json.append({"id":cart['id'],
                  "products":cart["products"],
                  "total":cart["total"],
                  "discount":cart["discountedTotal"],
                  "total_products":cart["totalProducts"],
                  "total_quatity":cart["totalQuantity"]
                  }) 
        cart_csv.append((cart["id"],
                    (cart["products"]),  
                    cart['total'],
                    cart['discountedTotal'],
                    cart['totalProducts'],
                    cart['totalQuantity']
                    ))
 

#load json
json.dump(cart_json,fp1)
print("New JSON file Created")

#load csv
csv_obj=csv.writer(fp2)
csv_obj.writerow(["id","products","total","discountedTotal","totalProducts","totalQuantity"])
csv_obj.writerows(cart_csv)
print("NEW CSV FILE CREATED SUCESSFULLY")


fp1.close()
fp2.close()

#load in mongodb
from pymongo import MongoClient
client=None
try:
    client=pymongo.MongoClient('mongodb://localhost:27017/')
    db=client["db1"]
    cart_data=db['carts']
    cart_data.insert_many(cart_json)
    print("inserted sucessfully")
except:
    print("err")
finally:
    pass
