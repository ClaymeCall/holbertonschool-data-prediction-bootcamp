import { useEffect, useState } from "react";
import AttractionCard from "./components/AttractionCard";
import Controls from "./components/Controls";
import { Frond, HeroScene, LogoMark } from "./components/Illustrations";
import { ATTRACTIONS, DAYS, HOURS, NEUTRAL, WEATHERS, fetchSeries } from "./wait";

export { API_URL } from "./wait";

const ERROR_MESSAGE = "Le service est momentanément indisponible. Réessayez.";

export default function App() {
  const [form, setForm] = useState({ day: "Saturday", hour: 14, weather: "Sunny", holiday: false });
  // "loading" | "success" | "error"; series stays null until a real response arrives.
  const [status, setStatus] = useState("loading");
  const [series, setSeries] = useState(null);
  const [typical, setTypical] = useState(null);

  const setField = (field, value) => setForm((f) => ({ ...f, [field]: value }));

  // Live update: the whole day is fetched for the chosen conditions. Changing only the hour
  // just selects another point of the series, so it triggers no request.
  useEffect(() => {
    const ctrl = new AbortController();
    setStatus("loading");
    setSeries(null); // old estimates never pass for fresh ones
    const timer = setTimeout(async () => {
      try {
        setSeries(await fetchSeries({ day: form.day, weather: form.weather, holiday: form.holiday }, ctrl.signal));
        setStatus("success");
      } catch {
        if (ctrl.signal.aborted) return; // superseded by a newer change
        setStatus("error");
      }
    }, 250); // debounce quick successive clicks
    return () => {
      clearTimeout(timer);
      ctrl.abort();
    };
  }, [form.day, form.weather, form.holiday]);

  // Typical-day baseline: neutral conditions, fetched once.
  useEffect(() => {
    const ctrl = new AbortController();
    fetchSeries({ day: NEUTRAL.day, weather: NEUTRAL.weather, holiday: NEUTRAL.holiday }, ctrl.signal)
      .then(setTypical)
      .catch(() => {});
    return () => ctrl.abort();
  }, []);

  const idx = HOURS.indexOf(form.hour);
  const dayLong = DAYS.find(([v]) => v === form.day)[2];
  const weatherLabel = WEATHERS.find(([v]) => v === form.weather)[1];
  const summary = `${dayLong} à ${form.hour} h · ${weatherLabel} · ${form.holiday ? "vacances scolaires" : "hors vacances scolaires"}`;

  let least = null;
  if (series) {
    const best = ATTRACTIONS.map((a) => ({ name: a.name, min: series[a.id][idx] })).sort((x, y) => x.min - y.min)[0];
    least = best;
  }

  return (
    <>
      <header className="relative overflow-hidden bg-jungle text-jungle-text">
        <Frond />
        <div className="relative z-10 mx-auto max-w-[1200px] px-6 pb-16 pt-6">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-3">
              <LogoMark />
              <span className="display text-2xl tracking-[.04em] text-bg">Jurassic Wait</span>
            </div>
            <span className="rounded-full border border-[#2F5A45] px-4 py-1.5 text-sm">Estimations de 9 h à 20 h</span>
          </div>

          <div className="mt-12 flex flex-wrap gap-12">
            <div className="flex-[1_1_380px]">
              <p className="text-sm font-semibold uppercase tracking-[.14em] text-amber">Tableau de bord du parc</p>
              <h1 className="mt-3 text-[clamp(44px,6vw,80px)] leading-[.95] text-bg">Combien de temps faut-il attendre ?</h1>
              <p className="mt-5 max-w-[460px] text-lg">
                Choisissez le jour, l'heure, la météo et les vacances scolaires : les estimations des trois attractions se mettent à jour instantanément.
              </p>
              <HeroScene />
            </div>
            <div className="flex-[1_1_520px]">
              <Controls form={form} setField={setField} />
            </div>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-[1200px] px-6 py-12">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h2 className="text-5xl leading-none">Temps d'attente estimés</h2>
            <p aria-live="polite" className="mt-2 text-ink-2">{summary}</p>
          </div>
          {least && (
            <p className="rounded-full bg-[#DCEBE0] px-4 py-2 text-[15px]">
              Le moins d'attente : <strong>{least.name}</strong>, {least.min} min
            </p>
          )}
        </div>

        {status === "error" && (
          <p role="alert" className="mt-6 rounded-xl border border-[#F6CFCF] bg-[#FBEAEA] p-4 text-[#7F1414]">
            {ERROR_MESSAGE}
          </p>
        )}

        <div className="mt-6 flex flex-wrap gap-6" aria-busy={status === "loading"}>
          {ATTRACTIONS.map((a) => (
            <AttractionCard
              key={a.id}
              attraction={a}
              series={series?.[a.id] ?? null}
              typical={typical?.[a.id] ?? null}
              hour={form.hour}
            />
          ))}
        </div>
      </main>

      <footer className="mx-auto flex max-w-[1200px] flex-wrap items-center justify-between gap-3 border-t border-line px-6 py-8 text-sm text-ink-2">
        <p className="max-w-[760px]">
          Estimations produites par un modèle entraîné sur des données fictives de temps d'attente du parc. Les durées réelles peuvent varier selon l'affluence du moment.
        </p>
        <span className="display text-lg tracking-[.04em] text-ink">Jurassic Wait</span>
      </footer>
    </>
  );
}
