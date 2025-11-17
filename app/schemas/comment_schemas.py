# comment_schemas.py

from app.extensions import ma
from app.models import Comentario
from marshmallow import fields

# Importamos UsuarioSchema usando string para evitar ciclos
# (no hacemos import directo)
# autor = fields.Nested("UsuarioSchema")

class ComentarioSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Comentario
        include_fk = True
        load_instance = True
        fields = (
            "id",
            "contenido",
            "created_at",
            "updated_at",
            "post_id",
            "usuario_id",
            "is_visible",
            "autor",
        )

    # Claves foráneas
    post_id = fields.Int()
    usuario_id = fields.Int()

    # Autor del comentario (solo dump)
    autor = ma.Nested("UsuarioSchema", only=("id", "username"), dump_only=True)


comentario_schema = ComentarioSchema()
comentarios_schema = ComentarioSchema(many=True)
