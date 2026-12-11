import { HOURS, levelOf } from "../wait";
import { AttractionIcon, Banner } from "./Illustrations";

// series / typical: arrays of minutes for HOURS, or null while no real response is available.
export default function AttractionCard({ attraction, series, typical, hour }) {
  const idx = HOURS.indexOf(hour);
  const wait = series ? series[idx] : null;
  const level = wait === null ? null : levelOf(wait);

  let delta = null;
  if (wait !== null && typical) {
    const diff = wait - typical[idx];
    delta =
      Math.abs(diff) >= 3
        ? { text: `${diff > 0 ? "+" : "−"}${Math.abs(diff)} min par rapport à une journée type`, color: diff > 0 ? "#8A2E08" : "#14532D" }
        : { text: "Dans la moyenne d'une journée type", color: "#3B4F43" };
  }

  const best = series ? series.indexOf(Math.min(...series)) : -1;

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
          <span className="text-[112px]">{wait === null ? "–" : wait}</span>
          <span className="text-xl text-ink-2">min d'attente</span>
        </p>
        <p className="mt-3 min-h-6 text-[15px] font-medium" style={{ color: delta?.color }}>
          {delta?.text}
        </p>
      </div>

      <div>
        <div className="h-3 overflow-hidden rounded-full bg-track">
          {level && (
            <div className="h-full rounded-full" style={{ width: `${Math.min(100, (wait / 90) * 100)}%`, background: level.bar }} />
          )}
        </div>
        <div className="mt-1 flex justify-between text-xs text-ink-3" aria-hidden="true">
          <span>0</span>
          <span>45</span>
          <span>90 min et +</span>
        </div>
      </div>

      <div className="border-t border-line pt-4">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h4 className="text-[15px] font-semibold text-ink-2">Au fil de la journée</h4>
          {series && (
            <p className="text-sm text-ink-2">
              Meilleur créneau : <strong>{HOURS[best]} h ({series[best]} min)</strong>
            </p>
          )}
        </div>
        <div
          role="img"
          aria-label={
            series
              ? `Temps d'attente heure par heure. Meilleur créneau : ${HOURS[best]} h, ${series[best]} minutes.`
              : "Temps d'attente heure par heure : en cours de calcul."
          }
          className="mt-3 flex h-[76px] items-end gap-1"
        >
          {HOURS.map((h, i) => {
            const w = series ? series[i] : 0;
            const on = h === hour && level;
            return (
              <div
                key={h}
                title={series ? `${h} h : ${w} min` : undefined}
                className="flex-1 rounded-t"
                style={{ height: Math.max(6, (w / 120) * 76), background: on ? level.bar : "#BCCBC0" }}
              />
            );
          })}
        </div>
        <div className="mt-1 flex justify-between text-xs text-ink-3" aria-hidden="true">
          <span>9 h</span>
          <span>15 h</span>
          <span>20 h</span>
        </div>
      </div>
    </article>
  );
}
