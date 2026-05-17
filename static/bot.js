function sendMessage() {
  const inputElement = document.getElementById("user-input");
  const input = inputElement.value.trim();

  // Don't send anything if the input is empty
  if (!input) return;

  fetch("/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ message: input })
  })
  .then(response => {
    if (!response.ok) {
      throw new Error("Network response was not ok");
    }
    return response.json();
  })
  .then(data => {
    const chatBox = document.getElementById("chat-box");

    // Add user message to UI
    const userMsg = document.createElement("p");
    userMsg.classList.add("user-message");
    userMsg.textContent = "You: " + input;
    chatBox.appendChild(userMsg);

    // Add bot message to UI 
    // Note: changed data.message to data.response to match your Python code
    const botMsg = document.createElement("p");
    botMsg.classList.add("bot-message");
    botMsg.textContent = "Bot: " + (data.response || data.error);
    chatBox.appendChild(botMsg);

    // Clear input and scroll to bottom
    inputElement.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;
  })
  .catch(error => {
    console.error("Error:", error);
    // Optional: Show error message to user in the chat UI
  });
}