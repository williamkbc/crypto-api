# Crypto API

API de criptomoedas para estudos de DevOps.

## Tecnologias

- Python/Flask
- Docker
- Kubernetes
- GitHub Actions (CI/CD)

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Info da API |
| GET | `/health` | Health check |
| GET | `/prices` | Preços das criptos |
| GET | `/portfolio` | Listar portfolio |
| POST | `/portfolio` | Adicionar ao portfolio |

## Rodar Local
```bash
docker build -t crypto-api .
docker run -p 5000:5000 crypto-api
```

## Autor

Projeto de estudos DevOps
