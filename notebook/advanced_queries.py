# notebook/advanced_queries.py
from connect import db

libros = db.libros

# 9. Operadores lógicos
print("--- $and implícito ---")
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc['titulo'], doc['anio'])

print("\n--- $or ---")
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc['titulo'], doc['anio'])

print("\n--- $not ---")
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc['titulo'], doc['anio'])

print("\n--- $nor ---")
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}):
    print(doc['titulo'], doc['anio'])

# 10. Arrays, documentos embebidos y expresiones regulares
print("\n--- $all en categorias ---")
for doc in libros.find({'categorias': {'$all': ['novela', 'historia']}}):
    print(doc)

print("\n--- $size en categorias ---")
for doc in libros.find({'categorias': {'$size': 2}}):
    print(doc['titulo'])

print("\n--- $elemMatch en reseñas ---")
for doc in libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}):
    print(doc)

print("\n--- Documento embebido editorial ---")
for doc in libros.find({'editorial.nombre': 'Sudamericana'}):
    print(doc['titulo'], doc.get('editorial'))

print("\n--- Regex: títulos que empiezan con 'La' ---")
for doc in libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc['titulo'])

# 11. Ordenamiento, límites, saltos y conteo
print("\n--- Ordenar por año desc, saltar 2, limitar 5 ---")
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

count = libros.count_documents({'anio': {'$gte': 1900}})
print('\nCantidad de libros desde 1900:', count)
