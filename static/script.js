const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatMessages = document.getElementById("chatMessages");

const sendButton = chatForm.querySelector("button");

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

    sendButton.disabled = true;
    messageInput.disabled = true;
    sendButton.textContent = "Sending...";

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
            let errorMessage = data.detail;

            if (Array.isArray(errorMessage)) {
                errorMessage = errorMessage
                    .map(error => error.msg)
                    .join(", ");
            }

            throw new Error(
                errorMessage || `HTTP Error ${response.status}`
            );
        }

        typingMessage.textContent =
            data.agent_response || "The agent returned an empty response.";

    } catch (error) {

        typingMessage.textContent =
            "Something went wrong: " + error.message;

    } finally {

        sendButton.disabled = false;
        messageInput.disabled = false;
        sendButton.textContent = "Send";

        messageInput.focus();
    }
});