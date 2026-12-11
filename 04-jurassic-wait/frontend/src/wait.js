// API access and wait-time helpers (thresholds are placeholders to confirm with the park).

// Base URL of the API, configurable via VITE_API_URL (see .env.example).
export const API_URL = import.meta.env.VITE_API_URL ?? "/api";

export const ATTRACTIONS = [
  { id: "t_rex_escape", name: "T-Rex Escape" },
  { id: "raptor_river", name: "Raptor River" },
  { id: "jurassic_safari", name: "Jurassic Safari" },
];

// The model is trained on 9..20 (the API rejects other hours).
export const HOURS = Array.from({ length: 12 }, (_, i) => i + 9);

// [api value, short label, long label]
export const DAYS = [
  ["Monday", "Lun", "Lundi"],
  ["Tuesday", "Mar", "Mardi"],
  ["Wednesday", "Mer", "Mercredi"],
  ["Thursday", "Jeu", "Jeudi"],
  ["Friday", "Ven", "Vendredi"],
  ["Saturday", "Sam", "Samedi"],
  ["Sunday", "Dim", "Dimanche"],
];
export const WEATHERS = [
  ["Sunny", "Ensoleillé"],
  ["Cloudy", "Nuageux"],
  ["Rainy", "Pluie"],
  ["Storm", "Orage"],
];

// Neutral conditions used for the "typical day" baseline (hour curve only).
export const NEUTRAL = { day: "Wednesday", weather: "Cloudy", holiday: 0 };

export const LEVELS = [
  { max: 15, label: "Attente courte", chip: "#DCEFE3", text: "#14532D", bar: "#1F7A4D" },
  { max: 35, label: "Attente modérée", chip: "#FBEBC6", text: "#6B4200", bar: "#B26A00" },
  { max: 60, label: "Attente longue", chip: "#FAD9C7", text: "#8A2E08", bar: "#C2410C" },
  { max: Infinity, label: "Attente très longue", chip: "#F6CFCF", text: "#7F1414", bar: "#991B1B" },
];
export const levelOf = (min) => LEVELS.find((l) => min <= l.max);

// One POST /predict; returns { attraction_id: minutes }. Throws on any non-2xx.
async function predict({ day, hour, weather, holiday }, signal) {
  const res = await fetch(`${API_URL}/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      day_of_week: day,
      hour,
      weather,
      is_school_holiday: Number(holiday),
    }),
    signal,
  });
  // fetch only rejects on network failure: HTTP 422/503 must be turned into errors.
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const data = await res.json();
  // Map by attraction_id: the array order is not guaranteed.
  return Object.fromEntries(data.predictions.map((p) => [p.attraction_id, Math.round(p.predicted_wait_time)]));
}

// Waits for every hour: { attraction_id: [minutes for 9..20] }.
export async function fetchSeries(conditions, signal) {
  const rows = await Promise.all(HOURS.map((hour) => predict({ ...conditions, hour }, signal)));
  return Object.fromEntries(ATTRACTIONS.map((a) => [a.id, rows.map((r) => r[a.id])]));
}
