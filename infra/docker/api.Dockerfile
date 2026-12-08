# syntax=docker/dockerfile:1
FROM node:24-alpine AS base
RUN npm i -g pnpm@12.26.0
WORKDIR /repo

FROM base AS build
COPY . .
RUN pnpm install --frozen-lockfile
RUN pnpm turbo run build --filter=@mmp/api...
# Eigenständiges Verzeichnis nur mit Produktionsabhängigkeiten der API
RUN pnpm --filter=@mmp/api deploy --prod /out

FROM node:24-alpine AS runtime
ENV NODE_ENV=production
WORKDIR /app
COPY --from=build /out .
USER node
EXPOSE 3000
HEALTHCHECK --interval=10s --timeout=3s CMD wget -qO- http://localhost:3000/health/live || exit 1
CMD ["node", "dist/main.js"]
