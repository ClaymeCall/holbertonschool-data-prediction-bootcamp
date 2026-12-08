// Base URL of the API, configurable via VITE_API_URL (see .env.example).
export const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

const ATTRACTIONS = [
  { id: "t_rex_escape", name: "T-Rex Escape" },
  { id: "raptor_river", name: "Raptor River" },
  { id: "jurassic_safari", name: "Jurassic Safari" },
];

export default function App() {
  // TODO(learner): state machine: "initial" | "loading" | "success" | "error".
  //   - no fake values in the initial state
  //   - prevent repeated submissions while loading
  //   - on error, clear old results and allow a retry

  return (
    <main className="mx-auto max-w-3xl p-4 sm:p-8">
      <h1 className="text-3xl font-bold">Jurassic Wait</h1>
      <p className="mt-2 text-gray-600">
        Estimez le temps d'attente de nos trois attractions selon le jour,
        l'heure, la météo et les vacances scolaires.
      </p>

      {/* TODO(learner): form with day_of_week (Monday..Sunday), hour (9-20),
          weather (Sunny/Cloudy/Rainy/Storm), is_school_holiday (0/1).
          French labels allowed, but sent values must match the API contract. */}

      {/* TODO(learner): fetch POST JSON to `${API_URL}/predict` (see Task 4
          contract). Handle 422/503 and network errors. */}

      <section className="mt-8 grid gap-4 sm:grid-cols-3">
        {ATTRACTIONS.map((a) => (
          <article key={a.id} className="rounded-lg border p-4">
            <h2 className="font-semibold">{a.name}</h2>
            <p className="text-xs text-gray-500">{a.id}</p>
            {/* TODO(learner): result card, show the predicted_wait_time received
                for this attraction_id, in minutes (map by id, not by index). */}
          </article>
        ))}
      </section>

      {/* TODO(learner): visible mention that estimates come from fictional data. */}
    </main>
  );
}
