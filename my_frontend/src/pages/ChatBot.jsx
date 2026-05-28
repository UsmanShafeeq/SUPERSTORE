import { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Send,
  Plus,
  Trash2,
  Copy,
  RefreshCw,
  MessageCircle,
  Search,
  ChevronDown,
} from "lucide-react";
import { useChatStore } from "../stores/chatStore";
import { useTheme } from "../contexts/ThemeContext";

const API_URL = "http://localhost:8000/api";

function ChatBot() {
  const { isDark } = useTheme();
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);
  const [message, setMessage] = useState("");
  const [selectedChat, setSelectedChat] = useState(null);
  const [showSidebar, setShowSidebar] = useState(true);
  const [searchQuery, setSearchQuery] = useState("");
  const [isTyping, setIsTyping] = useState(false);
  const [hoveredMessage, setHoveredMessage] = useState(null);
  const [copiedMessage, setCopiedMessage] = useState(null);
  const [llmStatus, setLlmStatus] = useState("checking");
  const [localMessages, setLocalMessages] = useState([]);

  const {
    addMessage,
    clearMessages,
    conversations,
    addConversation,
    deleteConversation,
    setActiveConversation,
  } = useChatStore();

  // Check LLM health
  useEffect(() => {
    checkLLMHealth();
  }, []);

  const checkLLMHealth = async () => {
    try {
      const response = await fetch(`${API_URL}/health/`);
      const data = await response.json();
      setLlmStatus(data.llm_available ? "connected" : "disconnected");
    } catch (err) {
      setLlmStatus("error");
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [localMessages]);

  const generateAIResponse = async (userMsg) => {
    try {
      const response = await fetch(`${API_URL}/chat/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: userMsg,
          history: localMessages.map((m) => ({
            role: m.sender === "user" ? "user" : "assistant",
            text: m.text,
          })),
        }),
      });

      const data = await response.json();
      if (response.ok && data.response) {
        return data.response;
      }
      return "I couldn't process your request. Please try again.";
    } catch (err) {
      console.error("API Error:", err);
      return "Connection error. Make sure the backend server is running.";
    }
  };

  const handleSendMessage = async () => {
    if (!message.trim() || isTyping) return;

    const userMessage = {
      id: Date.now(),
      text: message,
      sender: "user",
      timestamp: new Date(),
      type: "text",
    };

    setLocalMessages((prev) => [...prev, userMessage]);
    addMessage(userMessage);
    setMessage("");
    setIsTyping(true);

    // Get AI response
    try {
      const aiResponse = await generateAIResponse(message);
      const aiMessage = {
        id: Date.now() + 1,
        text: aiResponse,
        sender: "ai",
        timestamp: new Date(),
        type: "text",
      };
      setLocalMessages((prev) => [...prev, aiMessage]);
      addMessage(aiMessage);
    } catch (err) {
      const errorMessage = {
        id: Date.now() + 1,
        text: "Sorry, there was an error processing your message.",
        sender: "ai",
        timestamp: new Date(),
        type: "error",
      };
      setLocalMessages((prev) => [...prev, errorMessage]);
      addMessage(errorMessage);
    }

    setIsTyping(false);
  };

  const handleNewChat = () => {
    clearMessages();
    setLocalMessages([]);
    const newConversation = {
      id: Date.now(),
      title: "New Conversation",
      date: new Date(),
      messageCount: 0,
    };
    addConversation(newConversation);
    setSelectedChat(newConversation.id);
    setActiveConversation(newConversation.id);
  };

  const handleCopyMessage = (text) => {
    navigator.clipboard.writeText(text);
    setCopiedMessage(text);
    setTimeout(() => setCopiedMessage(null), 2000);
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const suggestedQuestions = [
    "Show me today's sales summary",
    "What are the top performing products?",
    "Analyze customer trends",
    "Generate quarterly forecast",
  ];

  const filteredConversations = conversations.filter((conv) =>
    conv.title.toLowerCase().includes(searchQuery.toLowerCase()),
  );

  return (
    <div className="flex h-full bg-white dark:bg-gray-950 overflow-hidden">
      {/* Chat History Sidebar */}
      <motion.div
        initial={{ x: -300, opacity: 0 }}
        animate={{ x: showSidebar ? 0 : -300, opacity: showSidebar ? 1 : 0 }}
        transition={{ duration: 0.3 }}
        className={`${
          showSidebar ? "w-64" : "w-0"
        } bg-gray-50 dark:bg-gray-900 border-r border-gray-200 dark:border-gray-800 flex flex-col overflow-hidden shadow-lg`}
      >
        {/* New Chat Button */}
        <div className="p-4 border-b border-gray-200 dark:border-gray-800">
          <motion.button
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            onClick={handleNewChat}
            className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-gradient-to-r from-emerald-500 to-emerald-600 text-white rounded-lg font-medium hover:shadow-lg transition-all duration-200"
          >
            <Plus className="w-5 h-5" />
            New Chat
          </motion.button>
        </div>

        {/* Search */}
        <div className="p-3 border-b border-gray-200 dark:border-gray-800">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input
              type="text"
              placeholder="Search chats..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full pl-10 pr-3 py-2 bg-white dark:bg-gray-800 border border-gray-300 dark:border-gray-700 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500 transition-all"
            />
          </div>
        </div>

        {/* Chat History List */}
        <div className="flex-1 overflow-y-auto scrollbar-thin space-y-1 p-3">
          <AnimatePresence>
            {filteredConversations.length === 0 ? (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="p-4 text-center text-sm text-gray-500 dark:text-gray-400"
              >
                No conversations yet
              </motion.div>
            ) : (
              filteredConversations.map((conv) => (
                <motion.button
                  key={conv.id}
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  exit={{ opacity: 0, x: -20 }}
                  onClick={() => setSelectedChat(conv.id)}
                  className={`w-full text-left px-3 py-3 rounded-lg transition-all duration-200 group flex items-start justify-between ${
                    selectedChat === conv.id
                      ? "bg-emerald-100 dark:bg-emerald-900/30 border border-emerald-300 dark:border-emerald-600"
                      : "hover:bg-gray-100 dark:hover:bg-gray-800 border border-transparent"
                  }`}
                >
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-gray-900 dark:text-white truncate">
                      {conv.title}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                      {new Date(conv.date).toLocaleDateString()}
                    </p>
                  </div>
                  <motion.button
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    onClick={(e) => {
                      e.stopPropagation();
                      deleteConversation(conv.id);
                    }}
                    className="opacity-0 group-hover:opacity-100 p-1 text-red-600 hover:bg-red-50 dark:hover:bg-red-900/20 rounded transition-opacity"
                  >
                    <Trash2 className="w-4 h-4" />
                  </motion.button>
                </motion.button>
              ))
            )}
          </AnimatePresence>
        </div>
      </motion.div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Header */}
        <div className="sticky top-0 z-10 bg-white dark:bg-gray-900 border-b border-gray-200 dark:border-gray-800 px-6 py-4 flex items-center justify-between shadow-sm flex-shrink-0">
          <div>
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white">
              Nova AI Assistant
            </h2>
            <div className="flex items-center gap-2 mt-1">
              <span
                className={`inline-block w-2 h-2 rounded-full ${
                  llmStatus === "connected" ? "bg-emerald-500" : "bg-orange-500"
                }`}
              ></span>
              <p className="text-sm text-gray-500 dark:text-gray-400">
                {llmStatus === "connected"
                  ? "Ready to assist"
                  : "Connecting..."}
              </p>
            </div>
          </div>

          <motion.button
            whileHover={{ scale: 1.05 }}
            onClick={() => setShowSidebar(!showSidebar)}
            className="p-2 hover:bg-gray-100 dark:hover:bg-gray-800 rounded-lg transition-colors"
          >
            <ChevronDown
              className={`w-5 h-5 text-gray-600 dark:text-gray-300 transition-transform ${
                showSidebar ? "rotate-180" : ""
              }`}
            />
          </motion.button>
        </div>

        {/* Messages Area */}
        <div className="flex-1 overflow-y-auto scrollbar-thin px-6 py-6 space-y-4">
          {localMessages.length === 0 ? (
            // Empty State with Suggestions
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="h-full flex flex-col items-center justify-center"
            >
              <div className="w-20 h-20 bg-gradient-to-br from-emerald-500/10 to-emerald-600/10 rounded-full flex items-center justify-center mb-4">
                <MessageCircle className="w-10 h-10 text-emerald-600" />
              </div>
              <h3 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">
                Start a Conversation
              </h3>
              <p className="text-gray-500 dark:text-gray-400 mb-8 text-center max-w-md">
                Ask me anything about your sales, analytics, and business
                insights. I'm here to help.
              </p>

              {/* Suggested Questions */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3 w-full max-w-2xl">
                {suggestedQuestions.map((question, idx) => (
                  <motion.button
                    key={idx}
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: idx * 0.1 }}
                    whileHover={{ scale: 1.02 }}
                    onClick={() => {
                      setMessage(question);
                      inputRef.current?.focus();
                    }}
                    className="p-4 text-left bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg hover:border-emerald-500 dark:hover:border-emerald-500 transition-all hover:shadow-md group"
                  >
                    <p className="text-sm font-medium text-gray-900 dark:text-white group-hover:text-emerald-600 dark:group-hover:text-emerald-400 transition-colors">
                      {question}
                    </p>
                  </motion.button>
                ))}
              </div>
            </motion.div>
          ) : (
            // Messages List
            <AnimatePresence mode="popLayout">
              {localMessages.map((msg) => (
                <motion.div
                  key={msg.id}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -10 }}
                  onMouseEnter={() => setHoveredMessage(msg.id)}
                  onMouseLeave={() => setHoveredMessage(null)}
                  className={`flex ${
                    msg.sender === "user" ? "justify-end" : "justify-start"
                  }`}
                >
                  <div
                    className={`max-w-xs lg:max-w-md px-4 py-3 rounded-2xl group transition-all duration-200 ${
                      msg.sender === "user"
                        ? "bg-gradient-to-r from-emerald-500 to-emerald-600 text-white rounded-br-none shadow-md"
                        : `bg-gray-100 dark:bg-gray-800 text-gray-900 dark:text-white rounded-bl-none shadow-sm border ${
                            msg.type === "error"
                              ? "border-red-300 dark:border-red-600"
                              : "border-gray-200 dark:border-gray-700"
                          }`
                    }`}
                  >
                    {/* Message Content */}
                    <p className="text-sm leading-relaxed whitespace-pre-wrap">
                      {msg.text}
                    </p>

                    {/* Timestamp */}
                    <p
                      className={`text-xs mt-2 ${
                        msg.sender === "user"
                          ? "text-emerald-100"
                          : "text-gray-500 dark:text-gray-400"
                      }`}
                    >
                      {msg.timestamp.toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </p>

                    {/* Action Buttons */}
                    {hoveredMessage === msg.id && (
                      <motion.div
                        initial={{ opacity: 0, y: -5 }}
                        animate={{ opacity: 1, y: 0 }}
                        className={`flex gap-2 mt-3 -mx-1 ${
                          msg.sender === "user"
                            ? "justify-end"
                            : "justify-start"
                        }`}
                      >
                        <button
                          onClick={() => handleCopyMessage(msg.text)}
                          className={`p-1.5 rounded transition-colors ${
                            msg.sender === "user"
                              ? "hover:bg-emerald-700 text-emerald-100"
                              : "hover:bg-gray-200 dark:hover:bg-gray-700 text-gray-600 dark:text-gray-300"
                          }`}
                        >
                          {copiedMessage === msg.text ? (
                            <span className="text-xs">Copied!</span>
                          ) : (
                            <Copy className="w-4 h-4" />
                          )}
                        </button>
                        {msg.sender === "ai" && msg.type !== "error" && (
                          <button
                            onClick={async () => {
                              setIsTyping(true);
                              try {
                                const regenerated = await generateAIResponse(
                                  localMessages[localMessages.length - 2]
                                    ?.text || "",
                                );
                                const newMessage = {
                                  ...msg,
                                  id: Date.now(),
                                  text: regenerated,
                                };
                                setLocalMessages((prev) => [
                                  ...prev,
                                  newMessage,
                                ]);
                                addMessage(newMessage);
                              } catch (err) {
                                console.error("Regenerate error:", err);
                              }
                              setIsTyping(false);
                            }}
                            className="p-1.5 rounded hover:bg-gray-200 dark:hover:bg-gray-700 text-gray-600 dark:text-gray-300 transition-colors"
                          >
                            <RefreshCw className="w-4 h-4" />
                          </button>
                        )}
                      </motion.div>
                    )}
                  </div>
                </motion.div>
              ))}

              {/* Typing Indicator */}
              {isTyping && (
                <motion.div
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="flex justify-start"
                >
                  <div className="bg-gray-100 dark:bg-gray-800 px-4 py-3 rounded-2xl rounded-bl-none border border-gray-200 dark:border-gray-700">
                    <div className="flex gap-1">
                      {[0, 1, 2].map((i) => (
                        <motion.div
                          key={i}
                          animate={{ y: [0, -5, 0] }}
                          transition={{
                            duration: 0.6,
                            delay: i * 0.1,
                            repeat: Infinity,
                          }}
                          className="w-2 h-2 bg-gray-400 rounded-full"
                        />
                      ))}
                    </div>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          )}

          {/* Scroll to bottom reference */}
          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        <div className="sticky bottom-0 bg-white dark:bg-gray-900 border-t border-gray-200 dark:border-gray-800 px-6 py-4 shadow-lg flex-shrink-0">
          <div className="flex items-end gap-3">
            {/* File Upload */}
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="p-2 text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 rounded-lg transition-colors"
            >
              <svg
                className="w-5 h-5"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M12 4v16m8-8H4"
                />
              </svg>
            </motion.button>

            {/* Input Field */}
            <div className="flex-1 relative">
              <textarea
                ref={inputRef}
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Ask me about your sales, analytics, or business insights... (Shift+Enter for new line)"
                rows="1"
                disabled={isTyping || llmStatus !== "connected"}
                className="w-full px-4 py-3 bg-gray-100 dark:bg-gray-800 border border-gray-300 dark:border-gray-700 rounded-2xl text-sm text-gray-900 dark:text-white placeholder-gray-500 dark:placeholder-gray-400 resize-none focus:outline-none focus:ring-2 focus:ring-emerald-500 disabled:opacity-50 transition-all duration-200 max-h-32"
                style={{
                  minHeight: "44px",
                  lineHeight: "1.5",
                }}
              />
            </div>

            {/* Send Button */}
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={handleSendMessage}
              disabled={
                !message.trim() || isTyping || llmStatus !== "connected"
              }
              className="flex-shrink-0 p-2.5 bg-gradient-to-r from-emerald-500 to-emerald-600 text-white rounded-lg hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200"
            >
              <Send className="w-5 h-5" />
            </motion.button>
          </div>

          {/* Helper Text */}
          <p className="text-xs text-gray-500 dark:text-gray-400 mt-2">
            Press Enter to send, Shift+Enter for new line
          </p>
        </div>
      </div>
    </div>
  );
}

export default ChatBot;
