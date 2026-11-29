
// ========================================
// 1. GET HTML ELEMENTS
// ========================================

const chatForm = document.getElementById("chat-form");
const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendButton = document.getElementById("send-button");

const fileInput = document.getElementById("file-input");
const filePreview = document.getElementById("file-preview");


// ========================================
// 2. VARIABLES
// ========================================

// PDF selected from computer but not uploaded yet
let selectedFile = null;

// Filename of the PDF currently uploaded and being used
let activePDF = null;


// ========================================
// 3. ADD MESSAGE TO CHAT
// ========================================

function addMessage(text, className) {

    const message = document.createElement("div");

    message.classList.add("message", className);

    message.textContent = text;

    chatBox.appendChild(message);

    // Automatically scroll to latest message
    chatBox.scrollTop = chatBox.scrollHeight;

    return message;
}


// ========================================
// 4. READ SERVER RESPONSE
// ========================================

async function readResponse(response) {

    const contentType = response.headers.get("content-type") || "";

    // Check whether Flask returned JSON
    if (!contentType.includes("application/json")) {

        const text = await response.text();

        throw new Error(
            "Unexpected server response. " +
            "Check Flask terminal. Response: " +
            text.slice(0, 150)
        );
    }

    return await response.json();
}


// ========================================
// 5. SELECT PDF FILE
// ========================================

fileInput.addEventListener("change", function () {

    selectedFile = fileInput.files[0];

    if (!selectedFile) {

        filePreview.style.display = "none";
        filePreview.textContent = "";

        return;
    }

    // Check PDF extension
    if (!selectedFile.name.toLowerCase().endsWith(".pdf")) {

        addMessage("Please select a PDF file.", "bot-message");

        selectedFile = null;
        fileInput.value = "";

        filePreview.style.display = "none";
        filePreview.textContent = "";

        return;
    }

    // Show selected PDF filename
    filePreview.style.display = "block";

    filePreview.textContent = "📄 Attached: " + selectedFile.name;

});


// ========================================
// 6. UPLOAD PDF TO FLASK
// ========================================

async function uploadPDF(file) {

    const formData = new FormData();

    // Attach the PDF to the request
    formData.append("file", file);

    addMessage(
        "📤 Uploading and processing " + file.name + "...",
        "bot-message"
    );

    // Send PDF to Flask /upload route
    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await readResponse(response);

    // If Flask reports an error
    if (!response.ok) {

        throw new Error(data.error || "PDF upload failed.");
    }

    // Remember uploaded PDF filename
    activePDF = data.filename;

    addMessage(
        "✅ " + data.message,
        "bot-message"
    );

    return data;
}


// ========================================
// 7. SEND QUESTION TO AI
// ========================================

async function askAI(question) {

    // Send question AND active PDF filename to Flask
    const response = await fetch("/ask", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            question: question,
            source: activePDF
        })

    });

    const data = await readResponse(response);

    if (!response.ok) {

        throw new Error(data.error || "AI request failed.");
    }

    return data.answer;
}


// ========================================
// 8. HANDLE SEND BUTTON
// ========================================

chatForm.addEventListener("submit", async function (event) {

    // Prevent page refresh
    event.preventDefault();

    const question = userInput.value.trim();

    // Don't send empty questions
    if (!question) {
        return;
    }

    // Display user's question
    addMessage(question, "user-message");

    // Clear text input
    userInput.value = "";

    // Disable button during processing
    sendButton.disabled = true;
    sendButton.textContent = "Wait...";


    try {

        // --------------------------------
        // STEP A: UPLOAD PDF IF SELECTED
        // --------------------------------

        if (selectedFile) {

            await uploadPDF(selectedFile);

            // Clear file selection after successful upload
            selectedFile = null;
            fileInput.value = "";

            filePreview.style.display = "none";
            filePreview.textContent = "";
        }


        // --------------------------------
        // STEP B: CHECK IF PDF IS UPLOADED
        // --------------------------------

        if (!activePDF) {

            throw new Error(
                "Please attach a PDF first, then ask your question."
            );
        }


        // --------------------------------
        // STEP C: SHOW LOADING MESSAGE
        // --------------------------------

        const loadingMessage = addMessage(
            "🤔 Thinking...",
            "bot-message"
        );


        // --------------------------------
        // STEP D: ASK QWEN
        // --------------------------------

        const answer = await askAI(question);


        // --------------------------------
        // STEP E: DISPLAY ANSWER
        // --------------------------------

        loadingMessage.textContent = answer;

        chatBox.scrollTop = chatBox.scrollHeight;


    } catch (error) {

        // Display error in chat
        console.error("Chat error:", error);

        addMessage(
            "❌ Error: " + error.message,
            "bot-message"
        );

    } finally {

        // Re-enable Send button
        sendButton.disabled = false;
        sendButton.textContent = "Send";

        // Focus on input
        userInput.focus();

    }

});
