const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatMessages = document.getElementById("chatMessages");

function addMessage(text, sender) {
    const message = document.createElement("div");

    message.classList.add("message", `${sender}-message`);
    message.textContent = text;

    chatMessages.appendChild(message);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return message;
}

chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");

    messageInput.value = "";

    const typingMessage = addMessage("Thinking...", "assistant");

    const sendButton = chatForm.querySelector("button");
    sendButton.disabled = true;

    try {
        const response = await fetch("/agent", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        typingMessage.textContent = data.agent_response;

    } catch (error) {
        typingMessage.textContent = "Error: " + error.message;

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
});