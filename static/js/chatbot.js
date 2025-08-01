document.getElementById('messageArea').addEventListener('submit', sendMessage);

async function sendMessage(event) {
  event.preventDefault(); 

  const userInput = document.getElementById('humanInput').value;
  document.getElementById('humanInput').value = '';

  const messageList = document.getElementById('messageList');

  const userMsg = document.createElement('div');
  userMsg.classList.add('d-flex', 'justify-content-end', 'mb-4');
  userMsg.innerHTML = `<div class="msg_cotainer_send">${userInput}</div>`;
  messageList.appendChild(userMsg);

  const botMsg = document.createElement('div');
  botMsg.classList.add('d-flex', 'justify-content-start', 'mb-4');
  botMsg.innerHTML = `<div class="msg_cotainer">...</div>`;
  messageList.appendChild(botMsg);

  const response = await fetch('/gpt-api', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      system_settings: 'أنت مساعد ذكي يتحدث العربية.',
      user_input: userInput,
      chunk: false
    })
  });

  const reply = await response.text();
  botMsg.innerHTML = `<div class="msg_cotainer">${reply}</div>`;
}
