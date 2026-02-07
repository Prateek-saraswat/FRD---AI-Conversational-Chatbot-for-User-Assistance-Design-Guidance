import React from 'react';

const Sidebar: React.FC = () => {
  return (
    <aside className="chat-sidebar">
      <nav>
        <a href="/">Chat</a>
        <a href="/design">Design</a>
        <a href="/settings">Settings</a>
      </nav>
    </aside>
  );
};

export default Sidebar;
