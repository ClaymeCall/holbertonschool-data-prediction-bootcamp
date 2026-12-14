import { levelOf } from "../wait";
import { AttractionIcon, Banner } from "./Illustrations";

// minutes: the estimate received for this attraction, or null while there is no real response.
export default function AttractionCard({ attraction, minutes }) {
  const level = minutes === null ? null : levelOf(minutes);

  return (
    <article className="flex min-w-0 flex-[1_1_340px] flex-col gap-5 overflow-hidden rounded-3xl border border-line bg-surface p-7">
      <div className="-m-7 mb-0">
        <Banner id={attraction.id} />
      </div>

      <div className="flex items-center gap-3">
        <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-bg">
          <AttractionIcon id={attraction.id} />
        </span>
        <h3 className="flex-1 text-[32px] leading-none tracking-[.02em]">{attraction.name}</h3>
        {level && (
          <span className="rounded-full px-3 py-1 text-sm font-semibold" style={{ background: level.chip, color: level.text }}>
            {level.label}
          </span>
        )}
      </div>

      <div>
        <p className="display flex items-baseline gap-2 leading-[.85]">
          <span className="text-[112px]">{minutes === null ? "–" : minutes}</span>
          <span className="text-xl text-ink-2">{minutes === null ? "min" : "min d'attente environ"}</span>
        </p>
      </div>

      <div>
        <div className="h-3 overflow-hidden rounded-full bg-track">
          {level && (
            <div className="h-full rounded-full" style={{ width: `${Math.min(100, (minutes / 90) * 100)}%`, background: level.bar }} />
          )}
        </div>
        <div className="mt-1 flex justify-between text-xs text-ink-3" aria-hidden="true">
          <span>0</span>
          <span>45</span>
          <span>90 min et +</span>
        </div>
      </div>
    </article>
  );
}
