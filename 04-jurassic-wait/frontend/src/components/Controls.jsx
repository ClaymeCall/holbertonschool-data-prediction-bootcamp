import { DAYS, HOURS, WEATHERS } from "../wait";
import { WeatherIcon } from "./Illustrations";

function Chip({ selected, onClick, className = "", children }) {
  return (
    <button
      type="button"
      aria-pressed={selected}
      onClick={onClick}
      className={`min-h-11 cursor-pointer rounded-xl px-2 text-[15px] font-medium ${
        selected
          ? "bg-jungle text-bg"
          : "border-[1.5px] border-chip-border bg-bg text-ink"
      } ${className}`}
    >
      {children}
    </button>
  );
}

function Group({ legend, children }) {
  return (
    <fieldset className="min-w-0">
      <legend className="mb-2 text-[15px] font-semibold text-ink-2">{legend}</legend>
      <div className="flex flex-wrap gap-2">{children}</div>
    </fieldset>
  );
}

export default function Controls({ form, setField, onSubmit, loading }) {
  return (
    <form aria-label="Conditions de visite" onSubmit={onSubmit} className="flex flex-col gap-6 rounded-3xl bg-surface p-7 text-ink">
      <Group legend="Jour">
        {DAYS.map(([value, short, long]) => (
          <Chip key={value} selected={form.day === value} onClick={() => setField("day", value)} className="flex-[1_1_56px]">
            <span aria-hidden="true">{short}</span>
            <span className="sr-only">{long}</span>
          </Chip>
        ))}
      </Group>

      <Group legend="Heure">
        {HOURS.map((h) => (
          <Chip key={h} selected={form.hour === h} onClick={() => setField("hour", h)} className="flex-[1_1_52px]">
            {h} h
          </Chip>
        ))}
      </Group>

      <Group legend="Météo">
        {WEATHERS.map(([value, label]) => (
          <Chip
            key={value}
            selected={form.weather === value}
            onClick={() => setField("weather", value)}
            className="flex min-h-[68px] flex-[1_1_96px] flex-col items-center justify-center gap-1"
          >
            <WeatherIcon weather={value} />
            {label}
          </Chip>
        ))}
      </Group>

      <div className="flex items-center gap-3">
        <span id="holiday-label" className="text-[15px] font-semibold text-ink-2">
          Vacances scolaires
        </span>
        <button
          type="button"
          role="switch"
          aria-checked={form.holiday}
          aria-labelledby="holiday-label"
          onClick={() => setField("holiday", !form.holiday)}
          className="relative h-8 w-14 shrink-0 cursor-pointer rounded-full"
          style={{ background: form.holiday ? "#1B5E3F" : "#6F8176" }}
        >
          <span
            className="absolute top-1 h-6 w-6 rounded-full bg-white transition-[left]"
            style={{ left: form.holiday ? 28 : 4 }}
          />
        </button>
        <span className="text-[15px]" aria-hidden="true">{form.holiday ? "Oui" : "Non"}</span>
      </div>

      <button
        type="submit"
        disabled={loading}
        className="min-h-12 cursor-pointer rounded-xl bg-amber px-6 text-base font-semibold text-ink disabled:cursor-not-allowed disabled:opacity-60"
      >
        {loading ? "Calcul des estimations…" : "Estimer les temps d'attente"}
      </button>
    </form>
  );
}
