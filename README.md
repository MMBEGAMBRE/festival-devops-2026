## Festival DevOps Music Fest 2026

# Descripción
Proyecto desarrollado para la asignatura DevOps y Contenedores (Docker).

# Tecnologías Utilizadas

- HTML5
- CSS3
- Python
- Flask
- Docker
- Docker Compose
- Git
- GitHub

# Estructura del Proyecto

festival-devops/
│
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── database/
│
├── frontend/
│   ├── contacto.html
│   ├── Dockerfile
│   ├── index.html
│   ├── style.css
│   └── tickets.html
│
│
└── readme
└── docker-compose.yml

# Ramas Implementadas

- main
- feature-landing
- feature-backend
- feature-artistas
- feature-tickets
- feature-contacto

# Funcionalidades

- Landing Page del festival.
- API Flask para información del evento.
- Gestión de artistas.
- Compra de tickets.
- Página de contacto.

## Docker

Construcción:

```bash
docker compose build
```

Ejecución:

```bash
docker compose up -d
```

# Autor

Maileth Begambre
SENA - DevOps y Contenedores
