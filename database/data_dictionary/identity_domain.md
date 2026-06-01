# Identity Domain Data Dictionary

## REF_IDENTITY_ROLE

Tabla de referencia para roles del sistema.

Campos principales:

* `id`: identificador UUID del rol.
* `code`: código único del rol.
* `name`: nombre visible del rol.
* `description`: descripción funcional.
* `created_at`: fecha de creación del registro.

## LIN_IDENTITY_USER

Tabla operativa de usuarios del sistema.

Campos principales:

* `id`: identificador UUID del usuario.
* `full_name`: nombre completo.
* `email`: correo único.
* `password_hash`: hash de la contraseña del usuario.
* `role_id`: relación con `REF_IDENTITY_ROLE`.
* `status`: estado del usuario con dominio controlado.
* `created_at`: fecha de creación del registro.
* `updated_at`: fecha de última actualización.

Índices principales:

* `role_id`
* `status`

## HIS_IDENTITY_SESSION

Tabla histórica de sesiones de usuario.

Campos principales:

* `id`: identificador UUID de sesión.
* `user_id`: relación con `LIN_IDENTITY_USER`.
* `started_at`: inicio de sesión.
* `ended_at`: fin de sesión.
* `is_active`: indicador de sesión activa.

Índices principales:

* `(user_id, is_active)` — índice compuesto para búsqueda eficiente de sesiones activas por usuario

## AUD_IDENTITY_USER_LOG

Tabla de auditoría para cambios críticos en usuarios.

Campos principales:

* `id`: identificador UUID del registro de auditoría.
* `user_id`: relación con `LIN_IDENTITY_USER`.
* `action`: acción realizada (CREATED, UPDATED, BLOCKED, DELETED, etc.).
* `previous_values`: valores anteriores en formato JSONB.
* `new_values`: valores nuevos en formato JSONB.
* `performed_by`: UUID del usuario que realizó la acción.
* `created_at`: fecha de creación del registro de auditoría.

Relaciones:

* `user_id` -> `LIN_IDENTITY_USER.id`
* `performed_by` -> `LIN_IDENTITY_USER.id`

Índices principales:

* `user_id`
* `action`
* `created_at`
