from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

# ---------- TABLES ----------

class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    country = Column(String)
    born = Column(Integer)
    died = Column(Integer)

    books = relationship("Book", back_populates="author")

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    author_id = Column(Integer, ForeignKey("authors.id"))
    title = Column(String)
    pages = Column(Integer)
    publisher = Column(String)
    year = Column(Integer)

    author = relationship("Author", back_populates="books")

# ---------- DATABASE ----------

engine = create_engine("sqlite:///library_sqlalchemy.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# ---------- ADD TEST DATA ----------

if session.query(Author).count() == 0:

    a1 = Author(name="L.N.Tolstoi", country="Russia", born=1828, died=1910)
    a2 = Author(name="Victor Hugo", country="France", born=1802, died=1885)

    b1 = Book(title="War and Peace", pages=1225, publisher="The Russian Messenger", year=1869, author=a1)
    b2 = Book(title="Anna Karenina", pages=864, publisher="The Russian Messenger", year=1877, author=a1)
    b3 = Book(title="Les Miserables", pages=1463, publisher="A. Lacroix", year=1862, author=a2)

    session.add_all([a1,a2,b1,b2,b3])
    session.commit()

# ---------- QUERIES ----------

print("\nАвторы между годами X и Y")

X = 1800
Y = 1850

authors = session.query(Author).filter(Author.born.between(X,Y)).all()

for a in authors:
    print(a.name)


print("\nКниги авторов из России")

books = session.query(Book).join(Author).filter(Author.country=="Russia").all()

for b in books:
    print(b.title)


print("\nКниги больше N страниц")

N = 900

books = session.query(Book).filter(Book.pages > N).all()

for b in books:
    print(b.title)


print("\nАвторы с числом книг больше N")

N = 1

authors = (
    session.query(Author)
    .join(Book)
    .group_by(Author.id)
    .having(func.count(Book.id) > N)
    .all()
)

for a in authors:
    print(a.name)