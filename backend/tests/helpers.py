from datetime import datetime, timezone
from uuid import UUID

from app.modules.identity.domain.entities import User, UserStatus
from app.shared.authorization import AuthenticatedUser, get_current_user

ADMIN_USER_ID = UUID("00000000-0000-0000-0000-000000000001")
STUDENT_USER_ID = UUID("11111111-1111-1111-1111-111111111111")
TEACHER_USER_ID = UUID("22222222-2222-2222-2222-222222222222")

ADMIN_ROLE_ID = UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
STUDENT_ROLE_ID = UUID("bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb")
TEACHER_ROLE_ID = UUID("cccccccc-cccc-cccc-cccc-cccccccccccc")

_BASE_TIME = datetime(2026, 6, 1, tzinfo=timezone.utc)


def _make_admin_user() -> User:
    return User(
        id=ADMIN_USER_ID,
        full_name="Admin User",
        email="admin@oli.com",
        password_hash="fake",
        status=UserStatus.ACTIVE,
        role_id=ADMIN_ROLE_ID,
        created_at=_BASE_TIME,
        updated_at=_BASE_TIME,
    )


def _make_student_user() -> User:
    return User(
        id=STUDENT_USER_ID,
        full_name="Student User",
        email="student@oli.com",
        password_hash="fake",
        status=UserStatus.ACTIVE,
        role_id=STUDENT_ROLE_ID,
        created_at=_BASE_TIME,
        updated_at=_BASE_TIME,
    )


def _make_teacher_user() -> User:
    return User(
        id=TEACHER_USER_ID,
        full_name="Teacher User",
        email="teacher@oli.com",
        password_hash="fake",
        status=UserStatus.ACTIVE,
        role_id=TEACHER_ROLE_ID,
        created_at=_BASE_TIME,
        updated_at=_BASE_TIME,
    )


async def fake_get_current_user_admin() -> AuthenticatedUser:
    return AuthenticatedUser(user=_make_admin_user(), role_code="ADMIN")


async def fake_get_current_user_student() -> AuthenticatedUser:
    return AuthenticatedUser(user=_make_student_user(), role_code="STUDENT")


async def fake_get_current_user_teacher() -> AuthenticatedUser:
    return AuthenticatedUser(user=_make_teacher_user(), role_code="TEACHER")


def override_auth_admin() -> None:
    from app.main import app
    app.dependency_overrides[get_current_user] = fake_get_current_user_admin


def override_auth_student() -> None:
    from app.main import app
    app.dependency_overrides[get_current_user] = fake_get_current_user_student


def override_auth_teacher() -> None:
    from app.main import app
    app.dependency_overrides[get_current_user] = fake_get_current_user_teacher


VALID_SESSION_HEADER = {"X-Session-Id": "aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa"}
