"""Selector de implementaciones del repositorio."""

from repositorio.repositorio_mariadb import RepositorioMariaDB
from repositorio.repositorio_memoria import RepositorioMemoria
from repositorio.repositorio_mongo import RepositorioMongo


def crear_repositorio(cfg):
    tipo = cfg.get("app", "repositorio", fallback="").strip().lower()

    if tipo == "memoria":
        return RepositorioMemoria()

    elif tipo == "mariadb":
        return RepositorioMariaDB(
            host=cfg.get("mariadb", "host"),
            puerto=cfg.getint("mariadb", "puerto"),
            base=cfg.get("mariadb", "base"),
            usuario=cfg.get("mariadb", "usuario"),
            clave=cfg.get("mariadb", "clave")
        )

    elif tipo == "mongo":
        return RepositorioMongo(
            uri=cfg.get("mongo", "uri"),
            base=cfg.get("mongo", "base")
        )

    raise ValueError(
        f"Repositorio desconocido: '{tipo}'. Usa memoria, mariadb o mongo."
    )