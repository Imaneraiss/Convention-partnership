# --- ÉTAPE 1 : Build (Compilation avec Node) ---
FROM node:20-alpine AS builder

WORKDIR /app

# Copier les fichiers de dépendances et installer
COPY package*.json ./
RUN npm ci

# Copier le reste du code et compiler
COPY . .
RUN npm run build

# --- ÉTAPE 2 : Production (Servir avec Nginx) ---
FROM nginx:alpine

# Supprimer la config par défaut de Nginx
RUN rm /etc/nginx/conf.d/default.conf

# Copier notre config Nginx
COPY nginx.conf /etc/nginx/conf.d/

# Copier UNIQUEMENT les fichiers compilés depuis l'étape 1
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]