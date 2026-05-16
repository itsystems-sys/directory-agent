export type AgentStatus = "Built" | "In Build" | "Roadmap"

export type Department =
  | "marketing"
  | "sales"
  | "onboarding"
  | "fulfillment"
  | "retention"
  | "internal-ops"

export interface GithubState {
  repo_url: string | null
  repo_exists: boolean
  private?: boolean
  default_branch?: string | null
  pushed_at?: string | null
  latest_release_tag: string | null
  latest_release_date: string | null
  latest_release_url?: string | null
  github_status: "live" | "in_build" | "not_started" | "missing"
}

export interface Agent {
  slug: string
  name: string
  department: Department
  status: AgentStatus
  tier: 1 | 2 | 3 | null
  build_pack: string
  file: string
  featured_clients: string[]
  what_it_does: string
  when_needed: string[]
  inputs: string[]
  outputs: string[]
  integrations: string[]
  variations: string[]
  monthly_savings_low: number | null
  monthly_savings_high: number | null
  time_saved_hours_per_week: number | null
  github: GithubState
}

export interface DirectoryIndex {
  generated_at: string
  refreshed_at?: string
  agents: Agent[]
  by_department: Record<Department, number>
  by_status: Record<AgentStatus, number>
  by_github_status?: Record<string, number>
  github_owner?: string
  github_sync_error?: string
  orphan_repos?: string[]
}
