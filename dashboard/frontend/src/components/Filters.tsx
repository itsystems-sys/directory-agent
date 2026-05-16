import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"
import type { Department } from "@/types/agent"

const HUMAN: Record<Department, string> = {
  marketing: "Marketing",
  sales: "Sales",
  onboarding: "Onboarding",
  fulfillment: "Fulfillment",
  retention: "Retention",
  "internal-ops": "Internal Ops",
}

export function Filters({
  byDept,
  value,
  onChange,
}: {
  byDept: Record<Department, number>
  value: string
  onChange: (v: string) => void
}) {
  const depts = (Object.entries(byDept) as [Department, number][])
    .filter(([, count]) => count > 0)
    .sort((a, b) => HUMAN[a[0]].localeCompare(HUMAN[b[0]]))

  return (
    <div className="flex items-center gap-2">
      <Select
        value={value || "all"}
        onValueChange={(v) => onChange(v === "all" ? "" : v)}
      >
        <SelectTrigger className="w-[240px]">
          <SelectValue placeholder="All departments" />
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="all">All departments</SelectItem>
          {depts.map(([d, count]) => (
            <SelectItem key={d} value={d}>
              {HUMAN[d]} <span className="text-muted-foreground">({count})</span>
            </SelectItem>
          ))}
        </SelectContent>
      </Select>
    </div>
  )
}
