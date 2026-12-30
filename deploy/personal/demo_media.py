"""Render each demo photo once at build time, then copy it per media record."""
from pathlib import Path
from shutil import copyfile
from uuid import uuid4

from PIL import Image, ImageOps

SOURCES = Path("/app/scripts/demo_reservation_images")


def render(source):
    dest = Path("/tmp/rendered") / source.relative_to(SOURCES)
    dest.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
    image.thumbnail((960, 960))
    image.save(dest / "full.webp", "WEBP", quality=88)
    image.thumbnail((360, 360))
    image.save(dest / "thumb.webp", "WEBP", quality=85)


def import_asset(conn, store_id, owner, root, folders, source):
    from seed_reservation_stores import insert

    rendered = Path("/app/rendered") / source.relative_to(SOURCES)
    asset_id = uuid4()
    key = f"menu/{asset_id}"
    folder = root / key
    folder.mkdir(parents=True, exist_ok=False)
    folders.append(folder)
    for name in ("full.webp", "thumb.webp"):
        copyfile(rendered / name, folder / name)
    insert(conn, "media_assets", id=asset_id, owner_account_id=owner, store_id=store_id,
           storage_key=key, mime_type="image/webp", byte_size=(folder / "full.webp").stat().st_size,
           original_name=source.name, status="ready")
    return asset_id


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(render, (p for p in SOURCES.rglob("*") if p.is_file())))
