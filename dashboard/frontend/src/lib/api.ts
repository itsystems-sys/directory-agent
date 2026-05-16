import type { DirectoryIndex } from "@/types/agent"

// BASE_URL is set by Vite from the `base` config (e.g. "/directory/").
// The API lives under the same prefix as the dashboard.
const API_BASE = `${import.meta.env.BASE_URL}api`

export async function fetchDirectoryIndex(): Promise<DirectoryIndex> {
  const res = await fetch(`${API_BASE}/data`)
  if (!res.ok) throw new Error(`HTTP ${res.status} from ${API_BASE}/data`)
  return res.json()
}

export async function triggerRefresh(): Promise<{
  status: string
  refreshed_at: string
  github_sync_error: string | null
}> {
  const res = await fetch(`${API_BASE}/refresh`)
  if (!res.ok) throw new Error(`HTTP ${res.status} from ${API_BASE}/refresh`)
  return res.json()
}
