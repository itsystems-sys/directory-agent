import type { Department } from "@/types/agent"

// Tailwind classes per department badge. Tints chosen to be readable in both
// light and dark themes — the `/15` opacity backgrounds give a soft tint that
// reads as the badge color without competing with the card surface.
export const DEPT_BADGE_CLASS: Record<Department, string> = {
  marketing:
    "bg-pink-500/15 text-pink-700 dark:text-pink-300 border-transparent",
  sales:
    "bg-blue-500/15 text-blue-700 dark:text-blue-300 border-transparent",
  onboarding:
    "bg-amber-500/15 text-amber-700 dark:text-amber-300 border-transparent",
  fulfillment:
    "bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-transparent",
  retention:
    "bg-violet-500/15 text-violet-700 dark:text-violet-300 border-transparent",
  "internal-ops":
    "bg-slate-500/15 text-slate-700 dark:text-slate-300 border-transparent",
}

export function humanizeDept(d: string): string {
  return d.replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase())
}
