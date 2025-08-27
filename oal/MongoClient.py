from pymongo import MongoClient 
MONGO_URI='mongodb://localhost'
cliente=MongoClient('mongodb://localhost')
db=cliente['VUELOS']
coleccion=db['CANCELADOS']
#eps1=coleccion.find({"ideps":"1"})
eps1=coleccion.find().limit(10)
for r in eps1:
        print(r['ORIGIN_CITY'] + "[" + r['DEST_CITY'] + "] :" + str(r['ELAPSED_TIME']))

Y = coleccion.aggregate([
    { "$match": {"CANCELLED": 1} },
    { "$count": "total_cancelados" }
])

    