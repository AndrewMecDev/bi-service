from contextlib import contextmanager
from .db import SessionLocal

@contextmanager
def get_db():
    db = SessionLocal()
    try:
        # Sugerencia: usar un usuario MySQL con permisos SOLO LECTURA
        yield db
    finally:
        db.close()