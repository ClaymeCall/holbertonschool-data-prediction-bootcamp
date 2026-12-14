import { useState } from "react";
import AttractionCard from "./components/AttractionCard";
import Controls from "./components/Controls";
import { Frond, HeroScene, LogoMark } from "./components/Illustrations";
import { ATTRACTIONS, DAYS, WEATHERS, predict } from "./wait";

export { API_URL } from "./wait";

const ERROR_MESSAGE = "Le service est momentanément indisponible. Réessayez.";

const describe = ({ day, hour, weather, holiday }) => {
  const dayLong = DAYS.find(([v]) => v === day)[2];
  const weatherLabel = WEATHERS.find(([v]) => v === weather)[1];
  return `${dayLong} à ${hour} h · ${weatherLabel} · ${holiday ? "vacances scolaires" : "hors vacances scolaires"}`;
};

export default function App() {
  const [form, setForm] = useState({ day: "Saturday", hour: 14, weather: "Sunny", holiday: false });
  // "initial" | "loading" | "success" | "error"; result stays null until a real response arrives.
  const [status, setStatus] = useState("initial");
  const [result, setResult] = useState(null); // { conditions, minutes: { attraction_id: min } }

  const setField = (field, value) => setForm((f) => ({ ...f, [field]: value }));

  // One POST /predict per submission; the button is disabled while it runs.
  const submit = async (event) => {
    event.preventDefault();
    if (status === "loading") return;
    const conditions = { ...form };
    setStatus("loading");
    setResult(null); // old estimates never pass for fresh ones
    try {
      setResult({ conditions, minutes: await predict(conditions) });
      setStatus("success");
    } catch {
      setStatus("error");
    }
  };

  const minutes = result?.minutes ?? null;
  const stale = result !== null && JSON.stringify(result.conditions) !== JSON.stringify(form);
  const least = minutes
    ? ATTRACTIONS.map((a) => ({ name: a.name, min: minutes[a.id] })).sort((x, y) => x.min - y.min)[0]
    : null;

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
                Choisissez le jour, l'heure, la météo et les vacances scolaires, puis lancez l'estimation : vous obtenez le temps d'attente des trois attractions.
              </p>
              <HeroScene />
            </div>
            <div className="flex-[1_1_520px]">
              <Controls form={form} setField={setField} onSubmit={submit} loading={status === "loading"} />
            </div>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-[1200px] px-6 py-12">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h2 className="text-5xl leading-none">Temps d'attente estimés</h2>
            <p aria-live="polite" className="mt-2 text-ink-2">
              {status === "initial" && "Choisissez vos conditions de visite, puis lancez l'estimation."}
              {status === "loading" && "Calcul des estimations…"}
              {status === "success" && describe(result.conditions)}
              {status === "error" && "Aucune estimation à afficher."}
            </p>
            {stale && status === "success" && (
              <p className="mt-1 text-sm text-ink-2">Les conditions ont changé : relancez l'estimation pour les mettre à jour.</p>
            )}
          </div>
          {least && (
            <p className="rounded-full bg-[#DCEBE0] px-4 py-2 text-[15px]">
              Le moins d'attente : <strong>{least.name}</strong>, {least.min} min
            </p>
          )}
        </div>
        <p className="mt-3 text-sm text-ink-2">Estimations calculées à partir de données fictives. Les durées réelles peuvent varier.</p>

        {status === "error" && (
          <p role="alert" className="mt-6 rounded-xl border border-[#F6CFCF] bg-[#FBEAEA] p-4 text-[#7F1414]">
            {ERROR_MESSAGE}
          </p>
        )}

        <div className="mt-6 flex flex-wrap gap-6" aria-busy={status === "loading"}>
          {ATTRACTIONS.map((a) => (
            <AttractionCard key={a.id} attraction={a} minutes={minutes?.[a.id] ?? null} />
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
