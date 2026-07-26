import { useState } from "react";
import api from "../services/api";
import { useDataset } from "../context/DatasetContext";

function ChatBox() {
  const { dataset } = useDataset();

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!dataset) {
      alert("Please upload a dataset first.");
      return;
    }

    if (!question.trim()) return;

    const userMessage = {
      role: "user",
      text: question,
    };

    setMessages((prev) => [...prev, userMessage]);

    try {
      setLoading(true);

      const response = await api.post("/chat/", {
        question: question,
      });

      const aiMessage = {
        role: "assistant",
        text: response.data.answer,
      };

      setMessages((prev) => [...prev, aiMessage]);
      setQuestion("");

    } catch (err) {
      console.error(err);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "Unable to answer your question.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">

      <h2>💬 Chat With Dataset</h2>

      <div className="chat-window">
        {messages.length === 0 ? (
          <p className="placeholder">
            Ask anything about your uploaded dataset.
          </p>
        ) : (
          messages.map((msg, index) => (
            <div
              key={index}
              className={
                msg.role === "user"
                  ? "user-message"
                  : "bot-message"
              }
            >
              <strong>
                {msg.role === "user" ? "You" : "AI"}
              </strong>

              <p>{msg.text}</p>
            </div>
          ))
        )}
      </div>

      <div className="chat-input">
        <input
          type="text"
          placeholder="Ask a question..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              sendMessage();
            }
          }}
        />

        <button
          onClick={sendMessage}
          disabled={loading}
        >
          {loading ? "Thinking..." : "Send"}
        </button>
      </div>

    </div>
  );
}

export default ChatBox;