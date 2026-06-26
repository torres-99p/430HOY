#Comprobar si la instalacion a sido existosa
import pymongo

# Creación de una base de datos
# Importante: En MongoDB, una base de datos no se crea hasta que ¡Tiene contenido!
myclient = pymongo.MongoClient("mongodb://localhost:27017/")

mydb = myclient["mydatabase"]

# Puedes comprobar si existe una base de datos listando todas las bases de datos de tu sistema:
#print(myclient.list_database_names())

# Comprueba si "mydatabase" existe:
#dblist = myclient.list_database_names()
#if "mydatabase" in dblist:
  # print("The database exists.")

# Crea una colección llamada "clientes":
# Importante: En MongoDB, una colección no se crea hasta que ¡Tiene contenido!
#myclient = pymongo.MongoClient("mongodb://localhost:27017/")
#mydb = myclient["mydatabase"]

mycol = mydb["customers"]

# Devuelve una lista de todas las colecciones de tu base de datos:
#print(mydb.list_collection_names())

# Comprueba si existe la colección de "clientes":
#collist = mydb.list_collection_names()
#if "customers" in collist:
 # print("The collection exists.")

#Inserta un registro en la colección "clientes":
#myclient = pymongo.MongoClient("mongodb://localhost:27017/")
#mydb = myclient["mydatabase"]
#mycol = mydb["customers"]
#mydict = { "name": "John", "address": "Highway 37" }

#x = mycol.insert_one(mydict)

#Inserta otro registro en la colección "clientes" y devuelve el valor del campo:_id
#mydict = { "name": "Peter", "address": "Lowstreet 27" }

#x = mycol.insert_one(mydict)

#print(x.inserted_id)

#Insertar múltiples documentos
#myclient = pymongo.MongoClient("mongodb://localhost:27017/")
#mydb = myclient["mydatabase"]
#mycol = mydb["customers"]

#mylist = [
 # { "_id": 1, "name": "John", "address": "Highway 37"},
  #{ "_id": 2, "name": "Peter", "address": "Lowstreet 27"},
  #{ "_id": 3, "name": "Amy", "address": "Apple st 652"},
  #{ "_id": 4, "name": "Hannah", "address": "Mountain 21"},
  #{ "_id": 5, "name": "Michael", "address": "Valley 345"},
  #{ "_id": 6, "name": "Sandy", "address": "Ocean blvd 2"},
  #{ "_id": 7, "name": "Betty", "address": "Green Grass 1"},
  #{ "_id": 8, "name": "Richard", "address": "Sky st 331"},
  #{ "_id": 9, "name": "Susan", "address": "One way 98"},
  #{ "_id": 10, "name": "Vicky", "address": "Yellow Garden 2"},
  #{ "_id": 11, "name": "Ben", "address": "Park Lane 38"},
  #{ "_id": 12, "name": "William", "address": "Central st 954"},
  #{ "_id": 13, "name": "Chuck", "address": "Main Road 989"},
  #{ "_id": 14, "name": "Viola", "address": "Sideway 1633"}
#]

#x = mycol.insert_many(mylist)

#print list of the _id values of the inserted documents:
#print(x.inserted_ids)
#Encuentra el primer documento de la coleccion clientes:

#x = mycol.find_one()
#print (x)

#for x in mycol.find():
 #print (x)

#for x in mycol.find({},{"_id": 0, "name": 1, "address": 1}):
 #print (x)

#Muestra los que inician con esa letra 
#myquery = {"address": {"$regex": "^S"}}
#mydoc = mycol.find(myquery)
#for x in mydoc:
 #   print (x)

#Eliminar
#myquery = { "address": "Mountain 21" }

#mycol.delete_one(myquery)
#myquery = { "address": {"$regex": "^S"} }

#x = mycol.delete_many(myquery)

#print(x.deleted_count, " documents deleted.")

myquery = { "address": { "$regex": "^S" } }
newvalues = { "$set": { "name": "Minnie" } }

x = mycol.update_many(myquery, newvalues)

print(x.modified_count, "documents updated.")