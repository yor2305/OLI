from slowapi import Limiter
from slowapi.util import get_remote_address

# Limiter compartido para todo el backend.
# Se define en un módulo independiente para evitar import circular entre
# main.py y los routers que aplican límites por endpoint.
limiter = Limiter(key_func=get_remote_address, default_limits=[])
