html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Chatbot</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 flex items-center justify-center h-screen font-sans">

  <div class="w-full max-w-md bg-white shadow-lg rounded-2xl flex flex-col h-[600px]">
    
    <!-- Header -->
    <div class="bg-blue-600 text-white px-4 py-3 rounded-t-2xl flex items-center justify-between">
      <h1 class="font-semibold text-lg">Chatbot</h1>
      <span class="text-sm opacity-80">Online</span>
    </div>

    <!-- Messages container -->
    <div id="messages" class="flex-1 overflow-y-auto p-4 space-y-3 text-sm bg-gray-50">
      <!-- Messages will appear here -->
    </div>

    <!-- Input form -->
    <form onsubmit="sendMessage(event)" class="flex items-center border-t border-gray-200 p-3">
      <input id="messageText" 
             type="text" 
             placeholder="Type your message..." 
             class="flex-1 px-4 py-2 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 text-sm"/>
      <button class="ml-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition">Send</button>
    </form>
  </div>

  <script>
    var ws = new WebSocket("ws://localhost:8000/ws/123");
    ws.onmessage = function(event) {
        var messages = document.getElementById('messages');

        // Create message bubble
        var msg = document.createElement("div");
        msg.className = "bg-gray-200 px-3 py-2 rounded-lg max-w-[75%]";
        msg.textContent = event.data;

        messages.appendChild(msg);
        messages.scrollTop = messages.scrollHeight; // auto scroll
    };

    function sendMessage(event) {
        var input = document.getElementById("messageText");
        if (input.value.trim() !== "") {
            // Show user message on right
            var messages = document.getElementById('messages');
            var msg = document.createElement("div");
            msg.className = "bg-blue-500 text-white px-3 py-2 rounded-lg max-w-[75%] ml-auto";
            msg.textContent = input.value;
            messages.appendChild(msg);
            messages.scrollTop = messages.scrollHeight;

            ws.send(input.value);
            input.value = '';
        }
        event.preventDefault();
    }
  </script>
</body>
</html>


"""