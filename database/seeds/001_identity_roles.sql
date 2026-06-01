INSERT INTO "REF_IDENTITY_ROLE" (id, code, name, description)
VALUES
    ('00000000-0000-0000-0000-000000000001', 'STUDENT', 'Estudiante', 'Rol base para estudiantes'),
    ('00000000-0000-0000-0000-000000000002', 'TEACHER', 'Profesor', 'Rol base para docentes'),
    ('00000000-0000-0000-0000-000000000003', 'ADMIN', 'Administrador', 'Rol base para administradores')
ON CONFLICT (code) DO NOTHING;
