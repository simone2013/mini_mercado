/**
 * Sistema de Notificações Global (Alarme de Estoque)
 */

class NotificationSystem {
    constructor() {
        this.container = null;
        this.setupWebSocket();
    }

    ensureContainer() {
        if (!this.container) {
            this.container = document.querySelector('.notification-container');
            if (!this.container) {
                this.container = document.createElement('div');
                this.container.className = 'notification-container';
                document.body.appendChild(this.container);
            }
        }
    }

    setupWebSocket() {
        const protocol = window.location.protocol === 'https:' ? 'wss://' : 'ws://';
        const host = window.location.host;
        const wsUrl = `${protocol}${host}/ws`;
        
        console.log('📡 Conectando ao sistema de alarmes:', wsUrl);
        
        this.socket = new WebSocket(wsUrl);

        this.socket.onopen = () => {
            console.log('✅ Sistema de alarmes conectado.');
        };

        this.socket.onmessage = (event) => {
            try {
                const data = JSON.parse(event.data);
                this.handleMessage(data);
            } catch (err) {
                console.error('Erro ao processar mensagem do alarme:', err);
            }
        };

        this.socket.onclose = () => {
            console.warn('⚠️ Sistema de alarmes desconectado. Tentando reconectar em 5s...');
            setTimeout(() => this.setupWebSocket(), 5000);
        };
        
        this.socket.onerror = (err) => {
            console.error('❌ Erro no WebSocket do alarme:', err);
        };
    }

    handleMessage(data) {
        console.log('📩 Alarme recebido:', data);
        
        if (data.event === 'estoque_zerado') {
            this.show('error', `🚨 CRÍTICO: ${data.nome}`, `O produto acabou no estoque!`);
            if (typeof loadProducts === 'function') loadProducts();
        } else if (data.event === 'estoque_baixo') {
            this.show('warning', `⚠️ BAIXO ESTOQUE: ${data.nome}`, `Apenas ${data.quantidade} unidades restantes.`);
            if (typeof loadProducts === 'function') loadProducts();
        }
    }

    show(type, title, message) {
        console.log(`🛠️ Criando toast: ${type} - ${title}`);
        this.ensureContainer();
        const toast = document.createElement('div');
        toast.className = `notification ${type}`;
        
        const icon = type === 'error' ? '🚫' : (type === 'warning' ? '⚠️' : '✅');
        
        toast.innerHTML = `
            <div style="font-size: 24px;">${icon}</div>
            <div style="flex: 1;">
                <div style="font-weight: 700; font-size: 14px; margin-bottom: 2px;">${title}</div>
                <div style="font-size: 13px; color: rgba(255,255,255,0.7);">${message}</div>
            </div>
            <div style="cursor: pointer; opacity: 0.5;" onclick="this.parentElement.remove()">✕</div>
        `;

        this.container.appendChild(toast);

        // Auto remove after 8 seconds
        setTimeout(() => {
            toast.classList.add('fadeOut');
            setTimeout(() => toast.remove(), 300);
        }, 8000);
    }
}

// Inicializar de forma robusta
function initNotifications() {
    if (!window.notifications) {
        console.log('🚀 Inicializando sistema de notificações...');
        window.notifications = new NotificationSystem();
    }
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initNotifications);
} else {
    initNotifications();
}
