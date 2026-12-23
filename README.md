# py-geo-route-optimizer

## English
**Mid-level Python / Flask 3 project** implementing a Haversine distance/ETA matrix calculator and a nearest-neighbor delivery route optimizer, exposed through a clean Flask 3 Blueprint API.

### Features
- Great-circle Haversine distance calculation (`km`)
- Pairwise distance matrix generation
- Greedy nearest-neighbor route ordering with configurable speed and round-trip mode
- Flask 3 API blueprint (`GET /api/v1/health`, `POST /api/v1/optimize`)

### Run Tests
```bash
python -m unittest -v
```

### Run API (with Flask)
```bash
pip install flask
python app.py
```

---

## Português
**Projeto Python / Flask 3 (Pleno)** que implementa cálculo de matriz de distância/ETA via fórmula de Haversine e otimizador de rotas pelo vizinho mais próximo, exposto em um Blueprint Flask 3.

### Funcionalidades
- Cálculo de distância geodésica Haversine (`km`)
- Geração de matriz de distâncias entre paradas
- Ordenação gulosa (nearest-neighbor) com velocidade média configurável e modo ida-e-volta
- API Flask 3 (`GET /api/v1/health`, `POST /api/v1/optimize`)

### Executar Testes
```bash
python -m unittest -v
```
