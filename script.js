document.getElementById("messageForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const message = document.getElementById("message").value;
    const answer = document.getElementById("answer");

    answer.textContent = "Analyzing message...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        answer.textContent = data.answer;

    } catch (error) {
        answer.textContent = "An error occurred. Please try again.";
    }
});
