import { Card, CardContent } from "@/components/ui/card"
import type { AgentStatus } from "@/types/agent"

const STATUSES: { status: AgentStatus; label: string; tone: string }[] = [
  { status: "Built", label: "Built", tone: "text-status-built" },
  { status: "In Build", label: "In Build", tone: "text-status-in-build" },
  { status: "Roadmap", label: "Roadmap", tone: "text-status-roadmap" },
]

export function StatsBar({
  byStatus,
  total,
}: {
  byStatus: Record<AgentStatus, number>
  total: number
}) {
  return (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
      <Card className="py-0 gap-0">
        <CardContent className="px-4 py-4">
          <div className="text-[11px] font-medium uppercase tracking-wider text-muted-foreground">
            Total agents
          </div>
          <div className="mt-1 text-2xl font-semibold tabular-nums">{total}</div>
        </CardContent>
      </Card>
      {STATUSES.map(({ status, label, tone }) => (
        <Card key={status} className="py-0 gap-0">
          <CardContent className="px-4 py-4">
            <div className={`text-[11px] font-medium uppercase tracking-wider ${tone}`}>
              {label}
            </div>
            <div className="mt-1 text-2xl font-semibold tabular-nums">
              {byStatus[status] || 0}
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  )
}
