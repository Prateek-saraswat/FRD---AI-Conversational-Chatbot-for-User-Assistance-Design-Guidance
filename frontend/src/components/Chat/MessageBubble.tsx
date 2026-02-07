import React from 'react';

interface MessageBubbleProps {
  role: string;
  content: string;
}

const MessageBubble: React.FC<MessageBubbleProps> = ({ role, content }) => {
  return (
    <div className={`message-bubble ${role}`}>
      <div className="message-content">{content}</div>
    </div>
  );
};

export default MessageBubble;
