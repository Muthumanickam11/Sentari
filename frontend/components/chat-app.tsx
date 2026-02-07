'use client'

import { useState, useRef, useEffect } from 'react'
import ChatHeader from './chat-header'
import ChatMessages from './chat-messages'
import ChatInput from './chat-input'

interface Message {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: string | Date
}

export default function ChatApp() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      role: 'assistant',
      content: 'Hey there! 👋 I\'m your AI assistant. How can I help you today?',
      timestamp: new Date(Date.now() - 5000).toISOString(),
    },
  ])
  const [isLoading, setIsLoading] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSendMessage = async (content: string) => {
    if (!content.trim()) return

    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: content.trim(),
      timestamp: new Date().toISOString(),
    }

    setMessages((prev) => [...prev, userMessage])
    setIsLoading(true)

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: content.trim(),
          user_id: 'user_123', // Optional user ID
        }),
      })

      if (!response.ok) {
        throw new Error('Failed to fetch response from AI')
      }

      const data = await response.json()

      const assistantMessage: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: data.response,
        timestamp: new Date().toISOString(),
      }

      setMessages((prev) => [...prev, assistantMessage])
    } catch (error) {
      console.error('Error:', error)
      const errorMessage: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please make sure the backend is running.',
        timestamp: new Date().toISOString(),
      }
      setMessages((prev) => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  const generateResponse = (userInput: string): string => {
    const responses = [
      "That's a great question! Let me help you with that.",
      "I understand what you're asking. Here's what I think...",
      "Great point! I'd like to share some insights on that.",
      "I can definitely assist you with that. Here's my perspective...",
      "Interesting! Let me provide some helpful information.",
    ]

    const randomResponse =
      responses[Math.floor(Math.random() * responses.length)]
    return `${randomResponse}\n\nI'm here to help with whatever you need. Feel free to ask me anything!`
  }

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-background">
      <ChatHeader />
      <ChatMessages messages={messages} isLoading={isLoading} messagesEndRef={messagesEndRef} />
      <ChatInput onSendMessage={handleSendMessage} isLoading={isLoading} />
    </div>
  )
}
