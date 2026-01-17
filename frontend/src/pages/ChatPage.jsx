import { useState } from "react";
import "../styles/chat.css";

function ChatPage() {
  const [query, setQuery] = useState();
  const [content, setContent] = useState();

  const handleClick = async () => {
    const response = await fetch("http://localhost:5000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message: query,
      }),
    });
    const data = await response.json();
    setContent(data);
  };
  return (
    <div className="chatbox wrapper">
      <div className="chat-container">{content}</div>
      <div className="input-fields">
        <input onChange={(e) => setQuery(e.target.value)}/>
        <button onClick={handleClick}>➤</button>
      </div>
    </div>
  );
}

export default ChatPage;
