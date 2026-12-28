"""Create mock proof codes for local social signup without creating accounts."""
import hashlib
import json
import os
import secrets
from pathlib import Path
from urllib.parse import urlsplit
from uuid import uuid4

import psycopg

dsn = os.environ["DATABASE_URL"]
if os.environ.get("EATLOG_AUTH_DEV_MODE") != "1" or urlsplit(dsn).hostname != "db":
    raise SystemExit("Enable local mock verification for the personal Compose DB first")

path = Path("/app/.private/signup.json")
with psycopg.connect(dsn) as conn:
    name, identity = conn.execute("SELECT current_database(), system_identifier::text FROM pg_control_system()").fetchone()
    if name != "eatlog" or identity != os.environ["PERSONAL_DB_ID"]:
        raise SystemExit("Wrong database")
    if not path.exists():
        with path.open("x") as file:
            json.dump({f"personal_{i}": secrets.token_urlsafe(32) for i in range(1, 5)}, file, indent=2)
    for label, code in json.loads(path.read_text()).items():
        digest = hashlib.sha256(code.encode()).hexdigest()
        row = conn.execute("SELECT proof_hash FROM auth_mock_people WHERE label=%s", (label,)).fetchone()
        if row is None:
            conn.execute("INSERT INTO auth_mock_people(id,label,proof_hash,status) VALUES (%s,%s,%s,'active')",
                         (uuid4(), label, digest))
        elif row[0] != digest:
            raise SystemExit("Restore the original signup.json for this database")
print("Local signup codes ready")
