html = """
<!DOCTYPE html>
<html>
  <head>
    <title>Chatbot</title>
    <style>
      body {
        font-family: Arial, sans-serif;
        background: #f4f6f9;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        margin: 0;
      }

      .chat-container {
        width: 400px;
        max-width: 90%;
        height: 600px;
        background: #fff;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        display: flex;
        flex-direction: column;
        overflow: hidden;
      }

      .chat-header {
        background: #4f46e5;
        color: white;
        padding: 15px;
        text-align: center;
        font-size: 18px;
        font-weight: bold;
        position: sticky;
        top: 0;
        z-index: 1;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
      }

      .chat-messages {
        flex: 1;
        padding: 15px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        gap: 8px;
      }

      .message {
        max-width: 70%;
        padding: 10px 14px;
        border-radius: 18px;
        font-size: 14px;
        line-height: 1.4;
        word-wrap: break-word;
        white-space: pre-wrap;
        display: flex;
        align-items: flex-end;
        gap: 6px;
        animation: fadeIn 0.3s ease-in-out;
      }

      .message.user {
        background: #e0e7ff;
        align-self: flex-end;
        border-bottom-right-radius: 4px;
      }

      .message.bot {
        background: #f1f1f1;
        align-self: flex-start;
        border-bottom-left-radius: 4px;
      }

      .avatar {
        width: 28px;
        height: 28px;
        border-radius: 50%;
        background: #ddd;
        flex-shrink: 0;
      }

      .chat-input {
        display: flex;
        border-top: 1px solid #ddd;
      }

      .chat-input input {
        flex: 1;
        border: none;
        padding: 12px;
        font-size: 14px;
        outline: none;
      }

      .chat-input button {
        background: #4f46e5;
        border: none;
        color: white;
        padding: 0 20px;
        font-size: 14px;
        cursor: pointer;
        transition: background 0.2s;
      }

      .chat-input button:hover {
        background: #4338ca;
      }

      /* Typing dots */
      .typing {
        display: flex;
        align-items: center;
        gap: 4px;
        background: #f1f1f1;
        padding: 8px 12px;
        border-radius: 12px;
        align-self: flex-start;
      }

      .dot {
        width: 6px;
        height: 6px;
        background: #666;
        border-radius: 50%;
        animation: blink 1.4s infinite both;
      }

      .dot:nth-child(2) {
        animation-delay: 0.2s;
      }
      .dot:nth-child(3) {
        animation-delay: 0.4s;
      }

      @keyframes blink {
        0%, 80%, 100% { transform: scale(0.6); opacity: 0.5; }
        40% { transform: scale(1); opacity: 1; }
      }

      @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
      }
    </style>
  </head>
  <body>
    <div class="chat-container">
      <div class="chat-header">Chatbot</div>
      <div id="messages" class="chat-messages"></div>
      <form class="chat-input" onsubmit="sendMessage(event)">
        <input type="text" id="messageText" autocomplete="off" placeholder="Type a message..." />
        <button>Send</button>
      </form>
    </div>

    <script>
      var ws = new WebSocket("ws://localhost:8000/ws/123");

      var typingIndicator = document.createElement("div");
      typingIndicator.classList.add("typing");
      typingIndicator.innerHTML = '<div class="dot"></div><div class="dot"></div><div class="dot"></div>';

      ws.onmessage = function(event) {
        var messages = document.getElementById("messages");
        if (messages.contains(typingIndicator)) {
          messages.removeChild(typingIndicator);
        }
        var bubble = document.createElement("div");
        bubble.className = "message bot";
        bubble.innerHTML = '<div class="avatar"></div><div>' + event.data + '</div>';
        messages.appendChild(bubble);
        messages.scrollTop = messages.scrollHeight;
      };

      function sendMessage(event) {
        var input = document.getElementById("messageText");
        if (input.value.trim() !== "") {
          var messages = document.getElementById("messages");

          var message = document.createElement("div");
          message.className = "message user";
          message.innerHTML = '<div>' + input.value + '</div><div class="avatar"></div>';
          messages.appendChild(message);

          // Show typing
          messages.appendChild(typingIndicator);

          ws.send(input.value);
          input.value = "";
          messages.scrollTop = messages.scrollHeight;
        }
        event.preventDefault();
      }
    </script>
  </body>
</html>

"""