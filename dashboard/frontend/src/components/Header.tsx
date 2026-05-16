import { Boxes } from "lucide-react"
import { ThemeToggle } from "@/components/ThemeToggle"

export function Header({
  refreshedAt,
  syncError,
  githubOwner,
}: {
  refreshedAt?: string
  syncError?: string
  githubOwner?: string
}) {
  const lastSync = refreshedAt ? new Date(refreshedAt).toLocaleString() : "—"

  return (
    <header className="sticky top-0 z-40 w-full border-b bg-background/80 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="mx-auto flex h-14 max-w-[1600px] items-center justify-between px-4 sm:px-6 lg:px-8">
        <div className="flex items-center gap-3">
          <div className="flex h-8 w-8 items-center justify-center rounded-md bg-primary text-primary-foreground">
            <Boxes className="h-4 w-4" />
          </div>
          <div className="leading-tight">
            <h1 className="text-sm font-semibold tracking-tight">DobotAI Directory</h1>
            <p className="text-[11px] text-muted-foreground">
              {syncError ? (
                <span className="text-destructive">Sync error: {syncError}</span>
              ) : (
                <>
                  Last sync {lastSync}
                  {githubOwner && (
                    <>
                      <span className="mx-1.5 text-muted-foreground/50">·</span>
                      <a
                        href={`https://github.com/${githubOwner}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="hover:text-foreground hover:underline"
                      >
                        github.com/{githubOwner}
                      </a>
                    </>
                  )}
                </>
              )}
            </p>
          </div>
        </div>
        <ThemeToggle />
      </div>
    </header>
  )
}
