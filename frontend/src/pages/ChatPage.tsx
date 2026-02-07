import React, { useState } from 'react';
import ChatLayout from '../components/Layout/ChatLayout';
import ChatWindow from '../components/Chat/ChatWindow';
import InputArea from '../components/Chat/InputArea';

const ChatPage: React.FC = () => {
  const [messages, setMessages] = useState<Array<{role: string; content: string}>>([
    { role: 'assistant', content: 'Hello! I am your AI assistant. How can I help you today?' }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;
    
    const userMessage = input;
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setIsLoading(true);
    
    // TODO: Call API
    setTimeout(() => {
      setMessages(prev => [...prev, { role: 'assistant', content: 'This is a placeholder response.' }]);
      setIsLoading(false);
    }, 1000);
  };

  return (
    <ChatLayout>
      <ChatWindow messages={messages} isLoading={isLoading} />
      <InputArea 
        value={input}
        onChange={setInput}
        onSend={handleSend}
        isLoading={isLoading}
      />
    </ChatLayout>
  );
};

export default ChatPage;
