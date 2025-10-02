## 📦 Como subir o ambiente

### Subir containers:
```bash
usar qualquer uma das opções:

docker compose up -d --build (Opção para liberar o terminal)

docker compose up --build (Opção para acompanhar o log do que está acontecendo durante a criação do container)

docker compose up -d --build kafka redpanda-console order-db product-db inventory-db payment-db

docker compose up -d --build  order-db product-db inventory-db payment-db
```

### Parar e remover os containers caso precise:
```bash
docker compose down
```

### reiniciar:
```bash
docker-compose down
docker-compose up -d
```

### Parar, remover containers e volumes caso precise:
```bash
docker compose down -v
```

---

### Remover imagens (útil para limpar o cache) caso precise:
```bash
docker image prune -a
```

---

