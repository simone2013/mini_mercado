# Task 003: Mapa de Localização

## Descrição
Exibir mapa interativo com a localização do CEP informado, posicionado abaixo do modal de CEP.

## Subtarefas

### 3.1 Integração de Mapa
- [x] Integrar API de mapas (Leaflet/OpenStreetMap ou Google Maps)
- [x] Configurar API key (não necessário para OSM)
- [x] Definir coordenadas padrão (0, 0) antes da busca

### 3.2 Exibição do Mapa
- [x] Criar container do mapa abaixo do modal
- [x] Definir tamanho: 250px de altura (responsivo)
- [x] Adicionar marcadores customizados
- [x] Exibir popup com endereço no marcador

### 3.3 Geocodificação do CEP
- [x] Converter CEP para coordenadas (lat/lng)
- [x] Utilizar serviço de geocodificação (Nominatim)
- [x] Tratar casos de CEP não encontrado
- [x] Centralizar mapa no endereço

### 3.4 Interatividade do Mapa
- [x] Permitir zoom in/out
- [x] Permitir arrastar (drag)
- [x] Adicionar controles de navegação (Escala e Camadas)
- [x] Exibir satélite/rua toggle (OpenStreetMap / Esri Satellite)

### 3.5 Tratamento de Erros
- [x] Exibir mensagem se mapa não carregar
- [x] Exibir mensagem se coordenadas inválidas
- [x] Fallback: exibir apenas endereço sem mapa

---

## Referências
- [Leaflet.js](https://leafletjs.com/)
- [OpenStreetMap](https://www.openstreetmap.org/)
- [Nominatim (Geocoding)](https://nominatim.org/)

## Status
- [ ] Pendente
- [ ] Em Andamento
- [x] Concluído