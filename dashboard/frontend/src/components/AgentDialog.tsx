import { ExternalLink } from "lucide-react"
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog"
import { Badge } from "@/components/ui/badge"
import { Separator } from "@/components/ui/separator"
import { GithubIcon } from "@/components/icons"
import { DEPT_BADGE_CLASS, humanizeDept } from "@/lib/badges"
import type { Agent } from "@/types/agent"

function Section({
  title,
  children,
}: {
  title: string
  children: React.ReactNode
}) {
  return (
    <section className="space-y-1.5">
      <h4 className="text-[11px] font-semibold uppercase tracking-wider text-muted-foreground">
        {title}
      </h4>
      <div className="text-sm leading-relaxed">{children}</div>
    </section>
  )
}

function BulletList({ items }: { items: string[] }) {
  if (!items?.length) {
    return <p className="italic text-muted-foreground">None listed.</p>
  }
  return (
    <ul className="list-disc list-outside space-y-1 pl-5">
      {items.map((i, idx) => (
        <li key={idx}>{i}</li>
      ))}
    </ul>
  )
}

export function AgentDialog({
  agent,
  onOpenChange,
}: {
  agent: Agent | null
  onOpenChange: (open: boolean) => void
}) {
  if (!agent) return null

  const impact =
    agent.monthly_savings_low && agent.monthly_savings_high
      ? `$${agent.monthly_savings_low.toLocaleString()} – $${agent.monthly_savings_high.toLocaleString()}/month`
      : null

  return (
    <Dialog open={!!agent} onOpenChange={onOpenChange}>
      <DialogContent className="max-w-2xl max-h-[85vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle className="text-xl pr-6">{agent.name}</DialogTitle>
          <DialogDescription asChild>
            <div className="flex flex-wrap items-center gap-1.5 pt-2">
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
              <Badge variant="outline" className="font-normal">
                {agent.status}
              </Badge>
            </div>
          </DialogDescription>
        </DialogHeader>

        {agent.github.repo_url && (
          <a
            href={agent.github.repo_url}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 text-sm text-status-in-build hover:underline"
          >
            <GithubIcon className="h-3.5 w-3.5" /> View repo
            <ExternalLink className="h-3 w-3" />
            {agent.github.latest_release_tag && (
              <span className="text-muted-foreground">
                {" "}
                · latest: {agent.github.latest_release_tag}
              </span>
            )}
          </a>
        )}

        <Separator />

        <div className="space-y-5">
          <Section title="What it does">
            <p>{agent.what_it_does}</p>
          </Section>
          <Section title="When the client needs this">
            <BulletList items={agent.when_needed} />
          </Section>
          <Section title="Integrations">
            <BulletList items={agent.integrations} />
          </Section>
          <Section title="Impact">
            <p>
              {impact ? (
                <strong>{impact}</strong>
              ) : (
                <em className="text-muted-foreground">
                  TBD — no client data yet
                </em>
              )}
              {agent.time_saved_hours_per_week && (
                <span className="text-muted-foreground">
                  {" "}
                  · {agent.time_saved_hours_per_week} hrs/wk saved
                </span>
              )}
            </p>
          </Section>
          <Section title="Featured clients">
            {agent.featured_clients?.length ? (
              <p>{agent.featured_clients.join(", ")}</p>
            ) : (
              <p className="italic text-muted-foreground">None yet.</p>
            )}
          </Section>
        </div>
      </DialogContent>
    </Dialog>
  )
}
