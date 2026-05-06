from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#tabla intermedia libro_genero n-m
libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libros.id'), primary_key=True),
    db.Column('genero_id', db.Integer, db.ForeignKey('generos.id'), primary_key=True)
)

#autor
class Autor(db.Model):
    __tablename__ = 'autores'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(50))

    libros = db.relationship('Libro', backref='autor', cascade="all, delete")

#libro
class Libro(db.Model):
    __tablename__ = 'libros'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer)

    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'))

    generos = db.relationship('Genero', secondary=libro_genero, backref='libros')

# genero
class Genero(db.Model):
    __tablename__ = 'generos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)

# aqui vienen las funciones

def init_db():
    db.create_all()
    print("Base de datos creada")

def insertar_datos():
    if Autor.query.first():
        print("Datos ya existen")
        return

    # autores
    a1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombia")
    a2 = Autor(nombre="Isaac Newton", nacionalidad="Inglaterra")
    a3 = Autor(nombre="J.K. Rowling", nacionalidad="Reino Unido")

    # generos
    g1 = Genero(nombre="Ficción")
    g2 = Genero(nombre="Ciencia")
    g3 = Genero(nombre="Historia")
    g4 = Genero(nombre="Tecnología")

    # Libros
    l1 = Libro(titulo="Cien años de soledad", anio=1967, autor=a1)
    l2 = Libro(titulo="El amor en los tiempos del cólera", anio=1985, autor=a1)
    l3 = Libro(titulo="Principia Mathematica", anio=1687, autor=a2)
    l4 = Libro(titulo="Harry Potter 1", anio=1997, autor=a3)
    l5 = Libro(titulo="Harry Potter 2", anio=1998, autor=a3)

    # Relaciones N-M
    l1.generos = [g1]
    l2.generos = [g1, g3]
    l3.generos = [g2]
    l4.generos = [g1]
    l5.generos = [g1, g4]

    db.session.add_all([a1, a2, a3, g1, g2, g3, g4, l1, l2, l3, l4, l5])
    db.session.commit()

    print("Datos insertados")

def consultar_datos():
    print("\nAUTORES Y SUS LIBROS")
    for autor in Autor.query.all():
        print(autor.nombre)
        for libro in autor.libros:
            print("   -", libro.titulo)

    print("\nGENEROS Y SUS LIBROS")
    for genero in Genero.query.all():
        print(genero.nombre)
        for libro in genero.libros:
            print("   -", libro.titulo)

def actualizar_datos():
    libro = Libro.query.get(2)
    if libro:
        libro.titulo = "Titulo Actualizado"
        db.session.commit()
        print("Libro actualizado")
    else:
        print("No existe el libro con ID")

def eliminar_datos():
    autor = db.session.get(Autor, 2)  
    if autor:
        db.session.delete(autor)
        db.session.commit()
        print("Autor con ID eliminado junto a sus libros de forma cascada")
    else:
        print("No existe el autor con ID ")



if __name__ == '__main__':
    with app.app_context():
        init_db()
        #insertar_datos()
        #consultar_datos()
        #actualizar_datos()
        eliminar_datos()

    app.run(debug=True, use_reloader=False)