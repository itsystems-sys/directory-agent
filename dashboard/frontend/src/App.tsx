import { useEffect, useState } from "react"
import { ThemeProvider } from "@/components/ThemeProvider"
import { Header } from "@/components/Header"
import { StatsBar } from "@/components/StatsBar"
import { Filters } from "@/components/Filters"
import { KanbanBoard } from "@/components/KanbanBoard"
import { AgentDialog } from "@/components/AgentDialog"
import { fetchDirectoryIndex } from "@/lib/api"
import type { Agent, DirectoryIndex } from "@/types/agent"

export default function App() {
  const [data, setData] = useState<DirectoryIndex | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [selected, setSelected] = useState<Agent | null>(null)
  const [dept, setDept] = useState<string>("")

  useEffect(() => {
    fetchDirectoryIndex()
      .then(setData)
      .catch((e) => setError(String(e)))
  }, [])

  return (
    <ThemeProvider defaultTheme="system">
      <div className="min-h-screen bg-background text-foreground">
        <Header
          refreshedAt={data?.refreshed_at}
          syncError={data?.github_sync_error}
          githubOwner={data?.github_owner}
        />
        <main className="mx-auto max-w-[1600px] space-y-6 px-4 py-6 sm:px-6 lg:px-8">
          {error && (
            <div className="rounded-md border border-destructive/30 bg-destructive/10 px-4 py-3 text-sm text-destructive">
              Failed to load directory: {error}
            </div>
          )}
          {data && (
            <>
              <StatsBar byStatus={data.by_status} total={data.agents.length} />
              <Filters byDept={data.by_department} value={dept} onChange={setDept} />
              <KanbanBoard agents={data.agents} deptFilter={dept} onSelect={setSelected} />
            </>
          )}
        </main>
        <AgentDialog
          agent={selected}
          onOpenChange={(open) => !open && setSelected(null)}
        />
      </div>
    </ThemeProvider>
  )
}
