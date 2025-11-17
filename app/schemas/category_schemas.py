# category_schemas.py

from app.extensions import ma
from app.models import Categoria
from marshmallow import fields

class CategoriaSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Categoria
        load_instance = True
        fields = ("id", "nombre")

categoria_schema = CategoriaSchema()
categorias_schema = CategoriaSchema(many=True)
