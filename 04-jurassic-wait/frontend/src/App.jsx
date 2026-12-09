import { useState } from "react";

// Base URL of the API, configurable via VITE_API_URL (see .env.example).
export const API_URL = import.meta.env.VITE_API_URL ?? "/api";

const ATTRACTIONS = [
  { id: "t_rex_escape", name: "T-Rex Escape" },
  { id: "raptor_river", name: "Raptor River" },
  { id: "jurassic_safari", name: "Jurassic Safari" },
];

// French labels for the visitor, English values for the API contract.
const DAYS = [
  ["Monday", "Lundi"],
  ["Tuesday", "Mardi"],
  ["Wednesday", "Mercredi"],
  ["Thursday", "Jeudi"],
  ["Friday", "Vendredi"],
  ["Saturday", "Samedi"],
  ["Sunday", "Dimanche"],
];
const WEATHERS = [
  ["Sunny", "Ensoleillé"],
  ["Cloudy", "Nuageux"],
  ["Rainy", "Pluvieux"],
  ["Storm", "Orage"],
];
const HOURS = Array.from({ length: 12 }, (_, i) => i + 9); // 9..20

export default function App() {
  const [form, setForm] = useState({ day: "Saturday", hour: "14", weather: "Sunny", holiday: "0" });
  // "initial" | "loading" | "success" | "error"; results stays null until a real response.
  const [status, setStatus] = useState("initial");
  const [results, setResults] = useState(null);
  const [error, setError] = useState("");

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value });

  async function handleSubmit(e) {
    e.preventDefault();
    if (status === "loading") return; // no repeated submissions while a request is running
    setStatus("loading");
    setResults(null); // old estimates never pass for fresh ones
    setError("");
    try {
      const res = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          day_of_week: form.day,
          hour: Number(form.hour),
          weather: form.weather,
          is_school_holiday: Number(form.holiday),
        }),
      });
      // fetch only rejects on network failure: HTTP 422/503 must be turned into errors.
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      setResults(await res.json());
      setStatus("success");
    } catch {
      setResults(null);
      setError("Le service est momentanément indisponible. Réessayez.");
      setStatus("error");
    }
  }

  // Map minutes to attractions by attraction_id (the array order is not guaranteed).
  const minutesById =
    results &&
    Object.fromEntries(results.predictions.map((p) => [p.attraction_id, p.predicted_wait_time]));

  const field = "mt-1 w-full rounded border border-gray-300 p-2";

  return (
    <main className="mx-auto max-w-3xl p-4 sm:p-8">
      <h1 className="text-3xl font-bold">Jurassic Wait</h1>
      <p className="mt-2 text-gray-600">
        Estimez le temps d'attente de nos trois attractions selon le jour,
        l'heure, la météo et les vacances scolaires.
      </p>

      <form onSubmit={handleSubmit} className="mt-6 grid gap-4 sm:grid-cols-2">
        <label className="block text-sm font-medium">
          Jour
          <select className={field} value={form.day} onChange={update("day")}>
            {DAYS.map(([value, label]) => (
              <option key={value} value={value}>{label}</option>
            ))}
          </select>
        </label>
        <label className="block text-sm font-medium">
          Heure
          <select className={field} value={form.hour} onChange={update("hour")}>
            {HOURS.map((h) => (
              <option key={h} value={h}>{h} h</option>
            ))}
          </select>
        </label>
        <label className="block text-sm font-medium">
          Météo
          <select className={field} value={form.weather} onChange={update("weather")}>
            {WEATHERS.map(([value, label]) => (
              <option key={value} value={value}>{label}</option>
            ))}
          </select>
        </label>
        <label className="block text-sm font-medium">
          Vacances scolaires
          <select className={field} value={form.holiday} onChange={update("holiday")}>
            <option value="0">Non</option>
            <option value="1">Oui</option>
          </select>
        </label>
        <button
          type="submit"
          disabled={status === "loading"}
          className="rounded bg-emerald-700 px-4 py-2 font-semibold text-white disabled:opacity-50 sm:col-span-2"
        >
          {status === "loading" ? "Calcul des estimations…" : "Estimer les temps d'attente"}
        </button>
      </form>

      {status === "error" && (
        <p role="alert" className="mt-4 rounded border border-red-300 bg-red-50 p-3 text-red-800">
          {error}
        </p>
      )}

      <section className="mt-8 grid gap-4 sm:grid-cols-3">
        {ATTRACTIONS.map((a) => (
          <article key={a.id} className="rounded-lg border p-4">
            <h2 className="font-semibold">{a.name}</h2>
            <p className="text-xs text-gray-500">{a.id}</p>
            {status === "success" && minutesById?.[a.id] !== undefined && (
              <p className="mt-3 text-2xl font-bold">
                Environ {Math.round(minutesById[a.id])} min
              </p>
            )}
          </article>
        ))}
      </section>

      <p className="mt-6 text-sm text-gray-500">
        Estimations calculées à partir de données fictives. Les durées réelles peuvent varier.
      </p>
    </main>
  );
}
