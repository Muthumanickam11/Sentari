'use client'

import { Copy, Check } from 'lucide-react'
import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button'

interface MessageBubbleProps {
  message: {
    id: string
    role: 'user' | 'assistant'
    content: string
    timestamp: string | Date
  }
  isAssistant: boolean
}

export default function MessageBubble({ message, isAssistant }: MessageBubbleProps) {
  const [copied, setCopied] = useState(false)
  const [formattedTime, setFormattedTime] = useState('')

  useEffect(() => {
    const date = typeof message.timestamp === 'string' 
      ? new Date(message.timestamp) 
      : message.timestamp
    
    setFormattedTime(date.toLocaleTimeString([], {
      hour: '2-digit',
      minute: '2-digit',
    }))
  }, [message.timestamp])

  const copyToClipboard = () => {
    navigator.clipboard.writeText(message.content)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const formatTime = (timestamp: string | Date) => {
    const date = typeof timestamp === 'string' ? new Date(timestamp) : timestamp
    return date.toLocaleTimeString([], {
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  return (
    <div
      className={`group flex gap-3 ${
        isAssistant ? 'justify-start' : 'justify-end'
      }`}
    >
      {isAssistant && (
        <div className="mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-primary/15">
          <span className="text-sm font-bold text-primary">A</span>
        </div>
      )}

      <div className={`flex flex-col gap-1 ${isAssistant ? '' : 'items-end'}`}>
        <div
          className={`max-w-xs rounded-2xl px-4 py-3 lg:max-w-md xl:max-w-lg ${
            isAssistant
              ? 'bg-card text-card-foreground'
              : 'bg-primary text-primary-foreground'
          }`}
        >
          <p className="whitespace-pre-wrap break-words text-sm leading-relaxed">
            {message.content}
          </p>
        </div>

        <div className="flex items-center gap-2">
          <span className="text-xs text-muted-foreground">
            {formattedTime}
          </span>

          {isAssistant && (
            <Button
              variant="ghost"
              size="sm"
              onClick={copyToClipboard}
              className="h-6 w-6 p-0 opacity-0 transition-opacity group-hover:opacity-100"
            >
              {copied ? (
                <Check className="h-3.5 w-3.5 text-green-500" />
              ) : (
                <Copy className="h-3.5 w-3.5 text-muted-foreground" />
              )}
            </Button>
          )}
        </div>
      </div>

      {!isAssistant && (
        <div className="mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-accent/15">
          <span className="text-sm font-bold text-accent">U</span>
        </div>
      )}
    </div>
  )
}
