"""Initialize the Docker-only EatLog database before starting the API."""
import os
from urllib.parse import urlsplit

import psycopg
from scripts import migrate_auth


def main():
    dsn = os.environ["DATABASE_URL"]
    url = urlsplit(dsn)
    if (url.hostname, url.port, url.path) != ("db", 5432, "/eatlog") or url.query or url.fragment:
        raise RuntimeError("Expected the local Compose DB")
    with psycopg.connect(dsn, autocommit=True) as conn:
        conn.execute("SELECT pg_advisory_lock(478224785125)")
        migrate_auth.main(seed_demo=False)
        if os.getenv("EATLOG_SEED_DEMO_STORES") != "1":
            return
        if conn.execute("SELECT EXISTS (SELECT FROM stores)").fetchone()[0]:
            print("Existing stores found. Skipping demo setup.")
            return
        from seed import personal_database_identity, stores
        from demo_media import import_asset

        os.environ["PERSONAL_DB_ID"] = conn.execute(
            "SELECT system_identifier::text FROM pg_control_system()"
        ).fetchone()[0]
        stores.local_database_identity = personal_database_identity
        stores.import_asset = import_asset
        added, retained = stores.register_development_stores()
        print(f"Demo stores added: {added}, retained: {retained}")


if __name__ == "__main__":
    main()
