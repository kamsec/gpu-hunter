FROM node:16-alpine3.17 as dev
WORKDIR /frontend
COPY frontend/package.json ./
COPY frontend/yarn.lock ./
RUN yarn install
COPY frontend/ ./
RUN yarn build
CMD ["yarn", "run", "dev"]

FROM nginx:1.24.0-alpine3.17-slim as prod
COPY --from=dev frontend/dist/ /usr/share/nginx/html
COPY nginx/default.conf /etc/nginx/conf.d/default.conf
