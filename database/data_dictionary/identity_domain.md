# Identity Domain Data Dictionary

## REF_ROLE

Tabla de referencia para roles del sistema.

Campos principales:

* `id`: identificador UUID del rol.
* `code`: código único del rol.
* `name`: nombre visible del rol.
* `description`: descripción funcional.

## LIN_USER

Tabla operativa de usuarios del sistema.

Campos principales:

* `id`: identificador UUID del usuario.
* `full_name`: nombre completo.
* `email`: correo único.
* `role_id`: relación con `REF_ROLE`.
* `status`: estado del usuario.

## LIN_SESSION

Tabla operativa de sesiones de usuario.

Campos principales:

* `id`: identificador UUID de sesión.
* `user_id`: relación con `LIN_USER`.
* `started_at`: inicio de sesión.
* `ended_at`: fin de sesión.
* `is_active`: indicador de sesión activa.
