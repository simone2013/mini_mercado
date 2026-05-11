const API_URL = 'http://' + window.location.host + '/api';

// Toggle Forms
function toggleForm() {
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    if (loginForm) loginForm.classList.toggle('hidden');
    if (registerForm) registerForm.classList.toggle('hidden');
}

// Masks
const phoneMask = (value) => {
    if (!value) return "";
    value = value.replace(/\D/g, "");
    value = value.replace(/(\d{2})(\d)/, "($1) $2");
    value = value.replace(/(\d{5})(\d)/, "$1-$2");
    return value;
};

const cepMask = (value) => {
    if (!value) return "";
    value = value.replace(/\D/g, "");
    value = value.replace(/(\d{5})(\d)/, "$1-$2");
    return value;
};

const regTelefone = document.getElementById('reg-telefone');
if (regTelefone) {
    regTelefone.addEventListener('input', (e) => {
        e.target.value = phoneMask(e.target.value);
    });
}

const regCep = document.getElementById('reg-cep');
if (regCep) {
    regCep.addEventListener('input', (e) => {
        e.target.value = cepMask(e.target.value);
    });
}

// Register
const formRegister = document.getElementById('form-register');
if (formRegister) {
    formRegister.addEventListener('submit', async (e) => {
        e.preventDefault();
        const data = {
            nome: document.getElementById('reg-nome').value,
            email: document.getElementById('reg-email').value,
            telefone: document.getElementById('reg-telefone').value,
            cep: document.getElementById('reg-cep').value,
            tipo: document.getElementById('reg-tipo').value,
            rua: document.getElementById('reg-rua').value,
            numero: document.getElementById('reg-numero').value,
            bairro: document.getElementById('reg-bairro').value,
            senha: document.getElementById('reg-senha').value
        };

        try {
            const res = await fetch(`${API_URL}/auth/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            const result = await res.json();
            if (res.ok) {
                alert('Conta criada com sucesso! Faça login para continuar.');
                window.location.href = "login.html";
            } else {
                alert(result.error || 'Erro ao criar conta');
            }
        } catch (err) {
            console.error(err);
        }
    });
}

// Login
document.getElementById('form-login').addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const senha = document.getElementById('login-senha').value;

    try {
        const res = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, senha })
        });
        const result = await res.json();
        if (res.ok) {
            localStorage.setItem('token', result.token);
            localStorage.setItem('user', JSON.stringify(result.user));
            alert(`Bem-vindo, ${result.user.nome}!`);
            window.location.href = result.user.tipo === 'admin' ? 'admin.html' : 'login.html';
        } else {
            alert(result.message);
        }
    } catch (err) {
        console.error(err);
    }
});

// Add token to all fetch requests
const token = localStorage.getItem('token');
const authHeaders = token ? { Authorization: `Bearer ${token}` } : {};

// Example usage:
fetch(`${API_URL}/clientes`, {
    method: 'GET',
    headers: { ...authHeaders, 'Content-Type': 'application/json' }
});

