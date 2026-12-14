# DRAFT (task 7). Build context is ./frontend (compose: `build: ./frontend`).
# Assumes package.json + package-lock.json exist and `npm run build` outputs dist/.
# Do not put secrets in VITE_* variables: they end up in the public bundle.
# The browser calls the API at the relative path /api (proxied by nginx.conf).
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
HEALTHCHECK --interval=15s --timeout=5s --start-period=5s --retries=5 \
  CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1
