// DEV HELPER ONLY: returns a response in the exact Task 4 POST /predict shape,
// so you can develop the result cards before the backend is running.
// Do NOT wire it into the UI as a real success: the final app must display
// only what the API actually returned.
// Note: the array order is arbitrary, map results by attraction_id.
export async function mockPredict(_conditions) {
  return {
    predictions: [
      { attraction_id: "raptor_river", predicted_wait_time: 42.0 },
      { attraction_id: "t_rex_escape", predicted_wait_time: 76.5 },
      { attraction_id: "jurassic_safari", predicted_wait_time: 29.0 },
    ],
    model_name: "mock_model",
    model_version: "0.0.0-mock",
  };
}
