function sendMessage() {
    let input = document.querySelector(".chat-input input");
    let message = input.value.trim().toLowerCase();

    if (message === "") {
        alert("Please enter your question!");
        return;
    }

    let chatBox = document.querySelector(".chat-box");

    let userMessage = document.createElement("div");
    userMessage.className = "user-message";
    userMessage.textContent = input.value;
    chatBox.appendChild(userMessage);

    let reply = "";

    if (message === "hi" || message.includes("hello")) {
        reply = "Hello! Welcome to Smart Campus. How can I help you?";
    }
    else if (message.includes("library")) {
        reply = "The library is available on the college campus.";
    }
    else if (message.includes("timing")) {
        reply = "Please contact the college office for exact timings.";
    }
    else if (message.includes("office")) {
        reply = "The college office helps students with queries.";
    }
    else if (message.includes("computer lab")) {
        reply = "The computer lab is available on the college campus.";
    }
    else if (message.includes("canteen")) {
        reply = "The canteen is available for students inside the campus.";
    }
    else if (message.includes("classroom")) {
        reply = "Classrooms are located in the academic block.";
    }
    else if (message.includes("smart campus")) {
        reply = "Smart Campus uses AI to help students.";
    }
    else {
        reply = "Sorry, I don't know. Please contact the college office.";
    }

    let botMessage = document.createElement("div");
    botMessage.className = "bot-message";
    botMessage.textContent = reply;
    chatBox.appendChild(botMessage);

    input.value = "";
}
