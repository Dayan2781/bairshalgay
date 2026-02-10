console.log('Register JS loaded successfully!');

let userId = null;
let userEmail = null;

document.getElementById('togglePassword')?.addEventListener('click', function() {
    const passwordInput = document.getElementById('password');
    const type = passwordInput.type === 'password' ? 'text' : 'password';
    passwordInput.type = type;
    this.textContent = type === 'password' ? '👁️' : '🙈';
});

document.getElementById('toggleConfirmPassword')?.addEventListener('click', function() {
    const passwordInput = document.getElementById('confirmPassword');
    const type = passwordInput.type === 'password' ? 'text' : 'password';
    passwordInput.type = type;
    this.textContent = type === 'password' ? '👁️' : '🙈';
});

document.getElementById('registerForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    console.log('Form submitted!');
    
    const registerBtn = document.getElementById('registerBtn');
    const surname = document.getElementById('surname').value.trim();
    const name = document.getElementById('name').value.trim();
    const email = document.getElementById('email').value.trim();
    const phone = document.getElementById('phone').value.trim();
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    
    if (!surname || !name || !email || !password) {
        showError('errorMessage', 'Заавал бөглөх талбаруудыг бөглөнө үү');
        return;
    }
    
    if (password !== confirmPassword) {
        showError('errorMessage', 'Нууц үг таарахгүй байна');
        return;
    }
    
    if (password.length < 8) {
        showError('errorMessage', 'Нууц үг дор хаяж 8 тэмдэгт байх ёстой');
        return;
    }
    
    if (phone && phone.length !== 8) {
        showError('errorMessage', 'Утасны дугаар 8 оронтой байх ёстой');
        return;
    }
    
    registerBtn.disabled = true;
    registerBtn.innerHTML = 'Бүртгэж байна<span class="loading"></span>';
    
    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                surname: surname,
                name: name,
                email: email,
                phone: phone || null,
                password: password
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            userId = data.user_id;
            userEmail = email;
            
            document.getElementById('registerStep').classList.add('hidden');
            document.getElementById('verifyStep').classList.remove('hidden');
            document.getElementById('verifyEmail').textContent = email;
            
            showSuccess('successMessage', data.message || 'Баталгаажуулах код илгээлээ!');
        } else {
            showError('errorMessage', data.detail || 'Бүртгэлд алдаа гарлаа');
            registerBtn.disabled = false;
            registerBtn.textContent = 'Бүртгүүлэх';
        }
    } catch (error) {
        console.error('Register error:', error);
        showError('errorMessage', 'Сүлжээний алдаа гарлаа');
        registerBtn.disabled = false;
        registerBtn.textContent = 'Бүртгүүлэх';
    }
});

document.getElementById('verifyForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const verifyBtn = document.getElementById('verifyBtn');
    const code = document.getElementById('verifyCode').value.trim();
    
    if (!code || code.length !== 6) {
        showError('errorMessage', '6 оронтой код оруулна уу');
        return;
    }
    
    verifyBtn.disabled = true;
    verifyBtn.innerHTML = 'Баталгаажуулж байна<span class="loading"></span>';
    
    try {
        const response = await fetch(`${API_URL}/auth/verify/email`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                user_id: userId,
                code: code
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showSuccess('successMessage', 'Амжилттай! Нэвтрэх хуудас руу шилжиж байна...');
            setTimeout(() => {
                window.location.href = 'login.html?registered=success';
            }, 2000);
        } else {
            showError('errorMessage', data.detail || 'Буруу код');
            verifyBtn.disabled = false;
            verifyBtn.textContent = 'Баталгаажуулах';
        }
    } catch (error) {
        console.error('Verify error:', error);
        showError('errorMessage', 'Алдаа гарлаа');
        verifyBtn.disabled = false;
        verifyBtn.textContent = 'Баталгаажуулах';
    }
});