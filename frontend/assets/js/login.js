// Нууц үг харуулах/нуух
document.getElementById('togglePassword')?.addEventListener('click', function() {
    const passwordInput = document.getElementById('password');
    const type = passwordInput.type === 'password' ? 'text' : 'password';
    passwordInput.type = type;
    this.textContent = type === 'password' ? '👁️' : '🙈';
});

// Login form submit
document.getElementById('loginForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const loginBtn = document.getElementById('loginBtn');
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    if (!email || !password) {
        showError('errorMessage', 'Бүх талбарыг бөглөнө үү');
        return;
    }
    
    loginBtn.disabled = true;
    loginBtn.innerHTML = 'Нэвтэрч байна<span class="loading"></span>';
    
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            localStorage.setItem('access_token', data.access_token);
            localStorage.setItem('user', JSON.stringify(data.user));
            
            showSuccess('successMessage', 'Амжилттай нэвтэрлээ!');
            
            setTimeout(() => {
                if (data.user.is_admin) {
                    alert('Admin хэрэглэгч - Админ панел хараахан бэлэн биш');
                } else {
                    alert('Хэрэглэгч - Үндсэн хуудас хараахан бэлэн биш');
                }
            }, 1000);
            
        } else {
            if (response.status === 401) {
                showError('errorMessage', 'Имэйл эсвэл нууц үг буруу байна');
            } else if (response.status === 403) {
                showError('errorMessage', data.detail || 'Имэйл хаягаа баталгаажуулна уу');
            } else {
                showError('errorMessage', data.detail || 'Нэвтрэхэд алдаа гарлаа');
            }
            
            loginBtn.disabled = false;
            loginBtn.textContent = 'Нэвтрэх';
        }
        
    } catch (error) {
        console.error('Login error:', error);
        showError('errorMessage', 'Сүлжээний алдаа гарлаа. Backend ажиллаж байгаа эсэхийг шалгана уу.');
        loginBtn.disabled = false;
        loginBtn.textContent = 'Нэвтрэх';
    }
});