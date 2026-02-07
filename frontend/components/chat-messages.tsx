'use client'

import React from "react"

import { useRef, useEffect } from 'react'
import MessageBubble from './message-bubble'
import LoadingIndicator from './loading-indicator'

interface Message {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: string | Date
}

interface ChatMessagesProps {
  messages: Message[]
  isLoading: boolean
  messagesEndRef: React.RefObject<HTMLDivElement | null>
}

export default function ChatMessages({
  messages,
  isLoading,
  messagesEndRef,
}: ChatMessagesProps) {
  return (
    <div className="flex flex-1 flex-col overflow-y-auto bg-background">
      <div className="flex flex-col gap-4 p-6">
        {messages.length === 0 ? (
          <div className="flex h-full items-center justify-center">
            <div className="text-center">
              <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-primary/10">
                <span className="text-3xl">💬</span>
              </div>
              <h2 className="mb-2 text-xl font-semibold text-foreground">
                Start a conversation
              </h2>
              <p className="text-muted-foreground">
                Send a message to begin chatting with your AI assistant
              </p>
            </div>
          </div>
        ) : (
          <>
            {messages.map((message) => (
              <MessageBubble
                key={message.id}
                message={message}
                isAssistant={message.role === 'assistant'}
              />
            ))}
            {isLoading && <LoadingIndicator />}
            <div ref={messagesEndRef} />
          </>
        )}
      </div>
    </div>
  )
}
