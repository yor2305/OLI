# Seeds OLI

## Fuente ejecutable actual

La siembra ejecutable de datos base vive en `backend/src/app/core/seed.py` y corre durante el lifespan de FastAPI usando modelos ORM de SQLAlchemy.

## Snapshots documentales

Los archivos SQL en esta carpeta documentan los datos esperados para soporte y trazabilidad. No son la fuente ejecutable principal.

## Datos actuales

* `001_identity_roles.sql`: roles base `STUDENT`, `TEACHER`, `ADMIN`.
* `002_identity_users.sql`: usuarios de prueba documentados.
* `003_learning_competences.sql`: competencias base documentadas.
