document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');

    if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
            const emailOrUser = document.getElementById('email_or_username').value.trim();
            const password = document.getElementById('password').value;
            if (!emailOrUser || !password) {
                e.preventDefault();
                window.showToast('Please fill in all required fields.', 'danger');
            }
        });
    }

    if (registerForm) {
        registerForm.addEventListener('submit', (e) => {
            const username = document.getElementById('username').value.trim();
            const email = document.getElementById('email').value.trim();
            const password = document.getElementById('password').value;

            if (username.length < 3) {
                e.preventDefault();
                window.showToast('Username must be at least 3 characters.', 'danger');
                return;
            }

            if (password.length < 6) {
                e.preventDefault();
                window.showToast('Password must be at least 6 characters.', 'danger');
                return;
            }
        });
    }
});
