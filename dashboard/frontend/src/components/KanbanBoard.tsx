import { AgentCard } from "@/components/AgentCard"
import type { Agent, AgentStatus } from "@/types/agent"

const COLUMNS: { status: AgentStatus; tone: string; pill: string }[] = [
  {
    status: "Roadmap",
    tone: "text-status-roadmap",
    pill: "bg-status-roadmap/15 text-status-roadmap",
  },
  {
    status: "In Build",
    tone: "text-status-in-build",
    pill: "bg-status-in-build/15 text-status-in-build",
  },
  {
    status: "Built",
    tone: "text-status-built",
    pill: "bg-status-built/15 text-status-built",
  },
]

export function KanbanBoard({
  agents,
  deptFilter,
  onSelect,
}: {
  agents: Agent[]
  deptFilter: string
  onSelect: (a: Agent) => void
}) {
  const filtered = deptFilter
    ? agents.filter((a) => a.department === deptFilter)
    : agents

  return (
    <div className="grid gap-4 lg:grid-cols-3">
      {COLUMNS.map(({ status, tone, pill }) => {
        const cards = filtered
          .filter((a) => a.status === status)
          .sort((a, b) => a.name.localeCompare(b.name))
        return (
          <section
            key={status}
            className="rounded-lg border bg-card/40 flex flex-col"
          >
            <header className="flex items-center justify-between border-b px-3 py-2.5">
              <h2
                className={`text-[11px] font-semibold uppercase tracking-wider ${tone}`}
              >
                {status}
              </h2>
              <span
                className={`rounded-full px-2 py-0.5 text-[11px] font-medium tabular-nums ${pill}`}
              >
                {cards.length}
              </span>
            </header>
            <div className="flex-1 space-y-2.5 p-3">
              {cards.length === 0 ? (
                <div className="py-10 text-center text-xs text-muted-foreground">
                  Nothing here yet
                </div>
              ) : (
                cards.map((a) => (
                  <AgentCard key={a.slug} agent={a} onClick={() => onSelect(a)} />
                ))
              )}
            </div>
          </section>
        )
      })}
    </div>
  )
}
