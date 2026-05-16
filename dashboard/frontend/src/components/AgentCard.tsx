import { Tag } from "lucide-react"
import { Card } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { GithubIcon } from "@/components/icons"
import { DEPT_BADGE_CLASS, humanizeDept } from "@/lib/badges"
import type { Agent } from "@/types/agent"

export function AgentCard({
  agent,
  onClick,
}: {
  agent: Agent
  onClick: () => void
}) {
  const savings =
    agent.monthly_savings_low && agent.monthly_savings_high
      ? `$${agent.monthly_savings_low.toLocaleString()}–$${agent.monthly_savings_high.toLocaleString()}/mo`
      : null

  return (
    <Card
      onClick={onClick}
      className="group cursor-pointer p-3 gap-2 hover:border-foreground/20 hover:shadow-sm transition-all"
    >
      <div className="flex items-start justify-between gap-2">
        <h3 className="text-sm font-medium leading-snug">{agent.name}</h3>
        {agent.github.repo_url && (
          <a
            href={agent.github.repo_url}
            target="_blank"
            rel="noopener noreferrer"
            onClick={(e) => e.stopPropagation()}
            className="shrink-0 text-muted-foreground/70 transition-colors hover:text-foreground"
            aria-label="Open repo on GitHub"
          >
            <GithubIcon className="h-3.5 w-3.5" />
          </a>
        )}
      </div>
      <div className="flex flex-wrap items-center gap-1.5">
        <Badge
          variant="secondary"
          className={`font-medium ${DEPT_BADGE_CLASS[agent.department] || ""}`}
        >
          {humanizeDept(agent.department)}
        </Badge>
        {agent.tier && (
          <Badge variant="outline" className="font-normal">
            Tier {agent.tier}
          </Badge>
        )}
      </div>
      <div className="mt-1 flex items-center justify-between text-xs">
        <span className={savings ? "text-foreground" : "italic text-muted-foreground"}>
          {savings || "Impact TBD"}
        </span>
        {agent.github.latest_release_tag && (
          <span className="inline-flex items-center gap-1 text-status-built">
            <Tag className="h-3 w-3" /> {agent.github.latest_release_tag}
          </span>
        )}
      </div>
    </Card>
  )
}
