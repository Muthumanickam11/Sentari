'use client'

export default function LoadingIndicator() {
  return (
    <div className="flex gap-3">
      <div className="mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-primary/15">
        <span className="text-sm font-bold text-primary">A</span>
      </div>

      <div className="flex items-center gap-1 rounded-2xl bg-card px-4 py-3">
        <div className="h-2 w-2 rounded-full bg-muted-foreground/60 animate-bounce" />
        <div
          className="h-2 w-2 rounded-full bg-muted-foreground/60 animate-bounce"
          style={{ animationDelay: '0.15s' }}
        />
        <div
          className="h-2 w-2 rounded-full bg-muted-foreground/60 animate-bounce"
          style={{ animationDelay: '0.3s' }}
        />
      </div>
    </div>
  )
}
