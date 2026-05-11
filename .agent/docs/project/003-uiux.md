# Design UI/UX

## Paleta de Cores

| Cor | Hex | Uso |
|-----|-----|-----|
| Primária | `#2563EB` | Botões, links, highlights |
| Primária Escura | `#1D4ED8` | Hover states |
| Secundária | `#64748B` | Textos secundários |
| Fundo | `#F8FAFC` | Background geral |
| Fundo Card | `#FFFFFF` | Cards, modais |
| Texto Principal | `#1E293B` | Textos principais |
| Texto Secundário | `#64748B` | Labels, hints |
| Sucesso | `#22C55E` | Mensagens de sucesso |
| Erro | `#EF4444` | Mensagens de erro |
| Borda | `#E2E8F0` | Bordas, separadores |

---

## Tipografia

| Elemento | Fonte | Tamanho | Peso |
|----------|-------|---------|------|
| H1 | Inter | 32px | 700 |
| H2 | Inter | 24px | 600 |
| H3 | Inter | 20px | 600 |
| Body | Inter | 16px | 400 |
| Small | Inter | 14px | 400 |
| Caption | Inter | 12px | 400 |

---

## Componentes

### 1. Campo de Input
```
┌─────────────────────────────┐
│ Email                       │
├─────────────────────────────┤
│ usuario@email.com           │
└─────────────────────────────┘
```
- Borda: 1px solid `#E2E8F0`
- Border radius: 8px
- Padding: 12px 16px
- Focus: borda `#2563EB`, shadow `0 0 0 3px rgba(37,99,235,0.1)`

### 2. Botão Primário
```
┌─────────────────────────────┐
│     Entrar                  │
└─────────────────────────────┘
```
- Background: `#2563EB`
- Color: white
- Border radius: 8px
- Padding: 12px 24px
- Hover: `#1D4ED8`

### 3. Modal
```
┌─────────────────────────────────────┐
│  ×                    [X]           │
│                                     │
│  Informe seu CEP                   │
│  ┌─────────────────────────────┐    │
│  │ 00000-000                   │    │
│  └─────────────────────────────┘    │
│  ┌─────────────────────────────┐    │
│  │     Buscar Endereço          │    │
│  └─────────────────────────────┘    │
│                                     │
│  ┌─────────────────────────────┐    │
│  │  Mapa aqui                  │    │
│  └─────────────────────────────┘    │
└─────────────────────────────────────┘
```
- Background: white
- Border radius: 16px
- Shadow: `0 25px 50px -12px rgba(0,0,0,0.25)`
- Width: 480px (max)
- Padding: 24px

### 4. Mapa
```
┌─────────────────────────────┐
│                             │
│        🗺                   │
│                             │
│  [+] [-]  [satélite]       │
└─────────────────────────────┘
```
- Height: 300px
- Border radius: 12px
- Controles: zoom, camadas

---

## Espaçamento

| Nome | Valor |
|------|-------|
| xs | 4px |
| sm | 8px |
| md | 16px |
| lg | 24px |
| xl | 32px |
| 2xl | 48px |

---

## Breakpoints Responsivos

| Breakpoint | Largura |
|------------|---------|
| Mobile | < 640px |
| Tablet | 640px - 1024px |
| Desktop | > 1024px |

---

## Animações

| Elemento | Animação | Duração |
|----------|----------|---------|
| Modal open | fadeIn + scale | 200ms |
| Modal close | fadeOut + scale | 150ms |
| Button hover | backgroundColor | 150ms |
| Input focus | borderColor + shadow | 150ms |
| Loading spinner | rotate | 1s infinite |

---

## Data de Criação
2026-04-25