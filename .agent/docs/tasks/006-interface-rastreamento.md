# Task 006: Interface de Rastreamento (Mapa Vivo)

## Descrição
Evoluir a interface do mapa para suportar o rastreamento ativo, mostrando o movimento do entregador e informações dinâmicas sobre a entrega.

## Subtarefas

### 6.1 Componentes do Mapa (Leaflet)
- [x] Implementar marcador customizado para o entregador (ícone de moto/veículo)
- [x] Adicionar marcador para o destino final
- [x] Desenhar a rota (Polyline) entre o ponto de partida, entregador e destino

### 6.2 Animações e UX
- [x] Implementar transição suave do marcador entre atualizações de GPS (Interpolation)
- [x] Adicionar funcionalidade de "Center on Courier" (seguir entregador)
- [x] Criar Popups informativos no mapa (Nome do entregador, Placa, etc)

### 6.3 Dashboard de Status
- [x] Criar painel lateral com detalhes da entrega
- [x] Implementar barra de progresso visual da entrega
- [x] Adicionar logs de status (Pedido coletado, A caminho, Chegando, Entregue)

---

## Referências
- [Leaflet Polyline](https://leafletjs.com/reference.html#polyline)
- [Leaflet Marker Rotation/Animation Plugins](https://github.com/bbecquet/Leaflet.RotatedMarker)

## Status
- [ ] Pendente
- [ ] Em Andamento
- [x] Concluído
