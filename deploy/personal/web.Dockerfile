FROM node:22-alpine AS build
WORKDIR /web
COPY apps/web/package*.json ./
RUN npm ci
COPY apps/web/ ./
COPY deploy/personal/social-web.patch /tmp/social-web.patch
RUN apk add --no-cache patch && dos2unix src/customer-pages.tsx /tmp/social-web.patch && patch -p1 < /tmp/social-web.patch
RUN npm run build

FROM nginx:stable-alpine
COPY deploy/personal/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /web/dist/ /usr/share/nginx/html/
EXPOSE 80
