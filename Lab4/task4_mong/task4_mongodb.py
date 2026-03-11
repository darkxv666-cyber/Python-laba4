from pymongo import MongoClient

# ---------- CONNECT ----------

client = MongoClient("mongodb://localhost:27017/")
db = client["library"]

authors = db["authors"]
books = db["books"]

# ---------- ADD TEST DATA ----------

if authors.count_documents({}) == 0:

    authors.insert_many([
        {"_id":1, "name":"L.N.Tolstoi", "country":"Russia", "born":1828, "died":1910},
        {"_id":2, "name":"Victor Hugo", "country":"France", "born":1802, "died":1885}
    ])

    books.insert_many([
        {"title":"War and Peace","pages":1225,"author_id":1},
        {"title":"Anna Karenina","pages":864,"author_id":1},
        {"title":"Les Miserables","pages":1463,"author_id":2}
    ])

# ---------- QUERY 1 ----------

print("\nАвторы между X и Y")

X = 1800
Y = 1850

for a in authors.find({"born":{"$gte":X,"$lte":Y}}):
    print(a["name"])

# ---------- QUERY 2 ----------

print("\nКниги авторов из России")

for book in books.find():
    author = authors.find_one({"_id":book["author_id"]})
    if author["country"] == "Russia":
        print(book["title"])

# ---------- QUERY 3 ----------

print("\nКниги больше N страниц")

N = 900

for b in books.find({"pages":{"$gt":N}}):
    print(b["title"])

# ---------- QUERY 4 ----------

print("\nАвторы с числом книг больше N")

N = 1

for a in authors.find():
    count = books.count_documents({"author_id":a["_id"]})
    if count > N:
        print(a["name"])

input("\nНажмите Enter для выхода")