"""Load repository demo stores into this PC's isolated Compose database."""
import os
import sys
from urllib.parse import urlsplit

sys.path.insert(0, "/app/scripts")
import seed_reservation_stores as stores


def personal_database_identity(dsn):
    endpoint = urlsplit(dsn)
    identity = os.environ["PERSONAL_DB_ID"]
    if (endpoint.hostname, endpoint.port, endpoint.path) != ("db", 5432, "/eatlog") or not identity.isdigit():
        raise ValueError("Expected the personal Compose database")
    # check_database compares this independent db-container ID with pg_control_system.
    return identity


if __name__ == "__main__":
    stores.local_database_identity = personal_database_identity
    print("Stores added / retained:", stores.register_development_stores())
