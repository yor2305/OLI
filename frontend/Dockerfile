FROM node:22-alpine

RUN addgroup --system --gid 1001 appgroup && \
    adduser --system --uid 1001 --ingroup appgroup appuser

WORKDIR /app

COPY package.json ./
COPY package-lock.json ./

RUN npm ci

COPY . .

EXPOSE 5173

USER appuser

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
