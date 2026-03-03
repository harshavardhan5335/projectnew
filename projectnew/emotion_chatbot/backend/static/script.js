function addMessage(text, className) {
  const chatBox = document.getElementById("chat-box");

  const div = document.createElement("div");
  div.className = className;
  div.innerText = text;

  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

/* typing animation */

function typeMessage(text) {
  const chatBox = document.getElementById("chat-box");

  const div = document.createElement("div");
  div.className = "bot";

  chatBox.appendChild(div);

  let i = 0;

  function typing() {
    if (i < text.length) {
      div.innerText += text.charAt(i);
      i++;
      setTimeout(typing, 20);
    }
  }

  typing();
}

/* loading animation */

function showLoading() {
  const chatBox = document.getElementById("chat-box");

  const div = document.createElement("div");
  div.className = "bot typing";
  div.id = "loading";
  div.innerText = "AI is typing...";

  chatBox.appendChild(div);
}

/* remove loading */

function removeLoading() {
  const loading = document.getElementById("loading");
  if (loading) loading.remove();
}

/* send message */

function sendMessage() {
  const input = document.getElementById("user-input");

  const message = input.value;

  if (!message) return;

  addMessage(message, "user");

  input.value = "";

  showLoading();

  fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: message }),
  })
    .then((res) => res.json())
    .then((data) => {
      removeLoading();

      typeMessage(data.reply);
    });
}

/* camera emotion */

function detectEmotion() {
  showLoading();

  fetch("/camera_emotion")
    .then((res) => res.json())
    .then((data) => {
      removeLoading();

      addMessage("Detected emotion: " + data.emotion, "user");

      typeMessage(data.reply);
    });
}
