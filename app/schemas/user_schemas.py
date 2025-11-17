# user_schemas.py

from app.extensions import ma
from marshmallow import fields, validate

class UsuarioSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str()
    email = fields.Email()
    role = fields.Str()
    created_at = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)

usuario_schema = UsuarioSchema()
usuarios_schema = UsuarioSchema(many=True)


class RegisterSchema(ma.Schema):
    username = fields.Str(required=True, validate=validate.Length(min=3, max=64))
    email = fields.Email(required=True)
    password = fields.Str(required=True, load_only=True, validate=validate.Length(min=8))
    role = fields.Str(
        validate=validate.OneOf(["user", "admin", "moderator"]),
        load_default="user"
    )


class LoginSchema(ma.Schema):
    email = fields.Email(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=3))
