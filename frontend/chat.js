function send() {
  const msg = document.getElementById("msg").value;
  if (!msg) return;

  fetch("http://127.0.0.1:5000/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message: msg})
  })
  .then(res => res.json())
  .then(data => {
    const chat = document.getElementById("chat");

    data.forEach(r => {
      chat.innerHTML += `
        <div class="chat-msg">
          <b>${r.name}</b><br>
          ⭐ ${r.rating}<br>
          ${r.reason}
        </div>
      `;
    });
  });
}

function surprise() {
  fetch("http://127.0.0.1:5000/surprise")
    .then(res => res.json())
    .then(r => {
      const chat = document.getElementById("chat");
      chat.innerHTML += `
        <div class="chat-msg">
          🎉 <b>${r.name}</b><br>
          Surprise pick! Try something new today.
        </div>
      `;
    });
}


