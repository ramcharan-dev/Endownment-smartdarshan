import React, { useState } from 'react';
import { MessageCircle, Send } from 'lucide-react';
import { sendChatMessage } from '../../services/api';

const ChatWidget = () => {
  const [isOpen, setIsOpen] = useState(true);
  const [chatLanguage, setChatLanguage] = useState('en');
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  // Task 2: Handle sending messages to backend
  const handleSendMessage = async () => {
    if (!inputMessage.trim() || isLoading) return;

    const userMessage = inputMessage.trim();
    setInputMessage('');
    
    // Add user message to chat
    setMessages(prev => [...prev, { user: userMessage }]);
    setIsLoading(true);

    try {
      // Task 2: POST message to backend
      const response = await sendChatMessage(userMessage, chatLanguage);
      console.log('Chat response from backend:', response);
      
      // Add bot response to chat
      setMessages(prev => [...prev, { bot: response.response || response.message || 'I apologize, but I could not process your request.' }]);
    } catch (error) {
      console.error('Failed to send chat message:', error);
      setMessages(prev => [...prev, { 
        bot: 'I apologize, but I am unable to connect to the server right now. Please try again later.' 
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  if (!isOpen) {
    // Minimized state: small floating icon button
    return (
      <button
        type="button"
        className="fixed bottom-6 right-6 z-40 bg-gov-blue text-white rounded-full shadow-lg p-3 flex items-center justify-center hover:bg-blue-800 focus:outline-none"
        onClick={() => setIsOpen(true)}
        aria-label="Open Devotee Assistance Chat"
      >
        <MessageCircle className="w-6 h-6" />
      </button>
    );
  }

  return (
    <div className="fixed bottom-6 right-6 z-40">
      <div className="bg-white rounded-lg shadow-lg border-2 border-gray-200 p-4 w-80">
        <div className="flex items-center justify-between mb-3">
          <h4 className="font-semibold text-gray-900 flex items-center gap-2">
            <MessageCircle className="w-5 h-5 text-gov-blue" />
            Devotee Assistance
          </h4>
          <button
            type="button"
            className="text-gray-400 hover:text-gray-600"
            onClick={() => setIsOpen(false)}
            aria-label="Minimize chat"
          >
            ✕
          </button>
        </div>
        
        {/* Language Selector */}
        <div className="flex gap-2 mb-3">
          {['en', 'te', 'hi'].map((lang) => (
            <button
              key={lang}
              type="button"
              onClick={() => setChatLanguage(lang)}
              className={`px-3 py-1 text-xs rounded ${
                chatLanguage === lang
                  ? 'bg-gov-blue text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              {lang === 'en' ? 'English' : lang === 'te' ? 'తెలుగు' : 'हिंदी'}
            </button>
          ))}
        </div>
        
        {/* Chat Messages */}
        <div className="bg-gray-50 rounded-lg p-4 h-48 overflow-y-auto mb-3 space-y-3">
          {messages.length === 0 ? (
            <div className="text-sm text-gray-600 text-center py-8">
              <p>Welcome! How can I help you today?</p>
              <span className="text-xs text-gray-400 block mt-2">
                Select language to start conversation
              </span>
            </div>
          ) : (
            messages.map((msg, idx) => (
              <div key={idx} className="space-y-1">
                {msg.user && (
                  <div className="flex justify-end">
                    <div className="bg-gov-blue text-white rounded-lg px-3 py-2 max-w-[80%] text-sm">
                      {msg.user}
                    </div>
                  </div>
                )}
                {msg.bot && (
                  <div className="flex justify-start">
                    <div className="bg-white border border-gray-200 rounded-lg px-3 py-2 max-w-[80%] text-sm text-gray-800">
                      {msg.bot}
                    </div>
                  </div>
                )}
              </div>
            ))
          )}
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-white border border-gray-200 rounded-lg px-3 py-2 text-sm text-gray-500">
                Thinking...
              </div>
            </div>
          )}
        </div>
        
        {/* Input Area */}
        <div className="flex gap-2">
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={(e) => {
              if (e.key === 'Enter' && !isLoading && inputMessage.trim()) {
                handleSendMessage();
              }
            }}
            placeholder="Type your message..."
            className="flex-1 px-3 py-2 text-sm border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-gov-blue"
            disabled={isLoading}
          />
          <button
            onClick={handleSendMessage}
            disabled={isLoading || !inputMessage.trim()}
            className="px-4 py-2 bg-gov-blue text-white rounded-lg hover:bg-blue-800 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
          >
            <Send className="w-4 h-4" />
            Send
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatWidget;


