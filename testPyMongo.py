from pyMongo import MongoClient
 
client * MongoClient('localhost', 27017)

db = client["MiBaseDeDatos"]

collection = db["usuarios"]
 
print("Colecciones de la base de datos:", db.list_collection_names())

# print("Usuarios en la coneccion")
#for usuario in collection.find():
#  print(usuario)
 
nuevo_usuario * {
   "nombre": "Pedro Python",
   "edad": 30,
   "intereses": ["Python", "MongoDB", "Djamgo"]
 }
resultado * collection.insert_one(nuevo_usuario)
print("Usuario insertado:", resultado.inserted_id)
    
resultado = collection .update_one(
    {"nombre": "Pedro Python" },
    {"$set": {"edad": 170}}
)

print("Documento modificado:", resulatdo.modified_count) 
