FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package.json package-lock.json* ./

# Install dependencies
RUN npm ci --only=production && \
    npm cache clean --force

# Copy application files
COPY public ./public
COPY src ./src

# Expose port
EXPOSE 3000

# Environment
ENV REACT_APP_API_URL=http://backend:5000
ENV REACT_APP_ENVIRONMENT=production

# Start application
CMD ["npm", "start"]
