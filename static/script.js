async function updateBatteryStatus() {
    try {
        if ('getBattery' in navigator) {
            const battery = await navigator.getBattery();
            function update() {
                const level = Math.round(battery.level * 100);
                const chargingText = battery.charging ? ' ⚡' : '';
                const elements = document.querySelectorAll('.battery-status');
                elements.forEach(el => {
                    el.innerText = `${level}%${chargingText} 🔋`;
                });
            }
            update();
            battery.addEventListener('levelchange', update);
            battery.addEventListener('chargingchange', update);
        } else {
            const elements = document.querySelectorAll('.battery-status');
            elements.forEach(el => el.style.display = 'none');
        }
    } catch (e) {
        const elements = document.querySelectorAll('.battery-status');
        elements.forEach(el => el.style.display = 'none');
    }
}
updateBatteryStatus();

function startChat() {
    const coverPage = document.getElementById('cover-page');
    const chatContainer = document.getElementById('main-chat');
    
    coverPage.style.opacity = '0';
    coverPage.style.visibility = 'hidden';
    
    setTimeout(() => {
        coverPage.style.display = 'none';
        chatContainer.style.display = 'flex';
        document.getElementById('chat-box').scrollTop = document.getElementById('chat-box').scrollHeight;
        document.body.style.overflow = 'auto';
    }, 500);
}

async function sendMessage() {
    const inputField = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");
    const message = inputField.value.trim();
    if(!message) return;

    chatBox.innerHTML += `<div class="message user"><b>ຂ້ອຍ:</b> ${message}</div>`;
    inputField.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const res = await fetch('/send', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        const data = await res.json();

        chatBox.innerHTML += `<div class="message ai"><b>AI Buddy:</b> ${data.chat_reply}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    } catch (error) {
        chatBox.innerHTML += `<div class="message ai" style="color: #d9534f;">ເກີດຂໍ້ຜິດພາດໃນການເຊື່ອມຕໍ່</div>`;
    }
}

function goBackToCover() {
    const coverPage = document.getElementById('cover-page');
    const chatContainer = document.getElementById('main-chat');
    
    // ສະແດງໜ້າ Cover ກັບຄືນມາ
    coverPage.style.display = 'flex';
    setTimeout(() => {
        coverPage.style.opacity = '1';
        coverPage.style.visibility = 'visible';
    }, 10);
    
    // ເຊື່ອງໜ້າແຊັດ
    chatContainer.style.display = 'none';
    document.body.style.overflow = 'hidden';
}

function handleKey(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}