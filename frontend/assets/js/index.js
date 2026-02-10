// Хэрэглэгч шалгах
function checkAuth() {
    const token = localStorage.getItem('access_token');
    const userStr = localStorage.getItem('user');
    
    if (!token || !userStr) {
        window.location.href = 'login.html';
        return null;
    }
    
    return JSON.parse(userStr);
}

// Logout
function logout() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    window.location.href = 'login.html';
}

// Хуудас ачаалагдахад
document.addEventListener('DOMContentLoaded', () => {
    const user = checkAuth();
    
    if (user) {
        // Хэрэглэгчийн нэр харуулах
        const userName = document.getElementById('userName');
        if (userName) {
            userName.textContent = `${user.surname || ''} ${user.name || user.email}`.trim();
        }
        
        // Welcome мэдээлэл
        const welcomeMsg = document.getElementById('welcomeMessage');
        if (welcomeMsg) {
            const hour = new Date().getHours();
            let greeting = 'Өдрийн мэнд';
            if (hour < 12) greeting = 'Өглөөний мэнд';
            else if (hour < 18) greeting = 'Өдрийн мэнд';
            else greeting = 'Оройн мэнд';
            
            welcomeMsg.textContent = `${greeting}, ${user.name || user.email}! БайрШалгая системд тавтай морил.`;
        }
        
        // Admin бол admin panel руу redirect
        if (user.is_admin) {
            // Эсвэл admin товч нэмэх
            console.log('Admin хэрэглэгч');
        }
    }
});