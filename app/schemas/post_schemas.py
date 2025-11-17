# post_schemas.py

from app import ma
from marshmallow import fields, validate
from .category_schemas import CategoriaSchema

class PostSchema(ma.Schema):
    id = fields.Int(dump_only=True)

    titulo = fields.Str(required=True, validate=validate.Length(min=5, max=120))
    contenido = fields.Str(required=True, validate=validate.Length(min=10))

    categoria_ids = fields.List(fields.Int(), load_only=True)

    categorias = fields.List(
        fields.Nested(CategoriaSchema(only=("id", "nombre"))),
        dump_only=True
    )

    comentarios = fields.List(
        fields.Nested("ComentarioSchema"),
        dump_only=True
    )

    autor_id = fields.Int(dump_only=True, attribute="usuario_id")
    created_at = fields.DateTime(dump_only=True, attribute='created_at')
    updated_at = fields.DateTime(dump_only=True, attribute='updated_at')
    is_published = fields.Bool()

    class Meta:
        load_instance = True

post_schema = PostSchema()
posts_schema = PostSchema(many=True)
