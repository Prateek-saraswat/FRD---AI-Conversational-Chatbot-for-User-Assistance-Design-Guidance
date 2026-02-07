import React from 'react';
import Header from '../Chat/Header';
import Sidebar from '../Chat/Sidebar';

interface ChatLayoutProps {
  children: React.ReactNode;
}

const ChatLayout: React.FC<ChatLayoutProps> = ({ children }) => {
  return (
    <div className="chat-layout">
      <Header />
      <div className="chat-layout-body">
        <Sidebar />
        <main className="chat-main">{children}</main>
      </div>
    </div>
  );
};

export default ChatLayout;
