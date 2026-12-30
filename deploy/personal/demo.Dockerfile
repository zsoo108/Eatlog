FROM zsoo108/eatlog-backend@sha256:efc14457d3c955c730651eb270ef0d46d4c557de9c072c29a01526f00f178e12 AS base
FROM base AS photos
COPY scripts/demo_reservation_images/ /app/scripts/demo_reservation_images/
COPY deploy/personal/demo_media.py /app/
RUN python demo_media.py

FROM base
USER root
RUN install -d -m 0700 -o 10001 -g 10001 /app/.private
COPY scripts/seed_reservation_stores.py scripts/demo_reservation_stores*.json /app/scripts/
COPY --from=photos /tmp/rendered/ /app/rendered/
COPY deploy/personal/seed.py deploy/personal/bootstrap.py deploy/personal/demo_media.py /app/
COPY deploy/personal/social.py /app/apps/api/src/eatlog_api/social.py
USER 10001:10001
