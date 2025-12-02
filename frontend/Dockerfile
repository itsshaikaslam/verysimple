FROM node:18-alpine

WORKDIR /app

COPY package.json ./

# Force install specific versions to avoid v4 issues
RUN npm install && \
    npm install -D tailwindcss@3.3.5 postcss@8.4.31 autoprefixer@10.4.16

COPY . .

EXPOSE 5173

CMD ["npm", "run", "dev", "--", "--host"]
