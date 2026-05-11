# Task 005: Cálculo de ETA e Distância

## Descrição
Implementar a lógica de negócio para calcular o Tempo Estimado de Chegada (ETA) e a distância entre o entregador e o destino final em tempo real.

## Subtarefas

### 5.1 Lógica de Geoprocessamento
- [x] Integrar `geo.service.js` no fluxo de recebimento de coordenadas
- [x] Implementar cálculo de distância usando a fórmula de Haversine (já iniciado)
- [x] Refinar estimativa de tempo baseada em perfis de velocidade (moto, carro, bicicleta)

### 5.2 Integração com API de Roteamento
- [x] (Opcional) Avaliar integração com OSRM ou Google Maps para rotas reais (considerando trânsito)
- [x] Calcular distância seguindo vias (ao invés de linha reta, se possível)

### 5.3 Feedback em Tempo Real
- [x] Emitir evento `eta-update` via socket sempre que a posição mudar significativamente
- [x] Atualizar o componente de UI com "Chega em X min" e "Distância: Y km"
- [x] Implementar lógica de "Entregador próximo" (notificação quando < 500m)

---

## Referências
- [Haversine Formula](https://en.wikipedia.org/wiki/Haversine_formula)
- [OSRM API Documentation](http://project-osrm.org/docs/v5.24.0/api/)

## Status
- [ ] Pendente
- [ ] Em Andamento
- [x] Concluído
