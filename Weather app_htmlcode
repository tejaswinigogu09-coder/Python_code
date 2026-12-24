<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Weather App</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; min-height: 100vh; padding: 32px 16px; font-family: system-ui, sans-serif; color: #fff;
         background: linear-gradient(160deg, #0f2b4c, #1d6fa5); }
  main { max-width: 440px; margin: auto; }
  h1 { font-size: 1.6rem; }
  form { display: flex; gap: 8px; }
  input { flex: 1; min-width: 0; }
  input, button { font: inherit; padding: 12px 14px; border: 0; border-radius: 10px; }
  button { cursor: pointer; }
  form button { background: #ffc857; color: #14283a; font-weight: 600; }
  #places button { display: block; width: 100%; margin-top: 8px; text-align: left; background: #ffffff26; color: #fff; }
  #card { margin-top: 20px; padding: 24px; border-radius: 16px; background: #fff; color: #14283a; }
  #temp { font-size: 4rem; font-weight: 700; margin: 8px 0; }
  .row { display: flex; justify-content: space-between; padding: 10px 0; border-top: 1px solid #d5e0ea; }
</style>
</head>
<body>
<main>
  <h1>Weather App</h1>
  <form id="form">
    <input id="query" placeholder="City or village name" aria-label="City or village name" required>
    <button>Search</button>
  </form>
  <p id="status" aria-live="polite"></p>
  <div id="places"></div>
  <section id="card" hidden>
    <strong id="place"></strong>
    <div id="temp"></div>
    <div class="row"><span>Humidity</span><strong id="humidity"></strong></div>
    <div class="row"><span>Wind speed</span><strong id="wind"></strong></div>
  </section>
</main>
<script>
const $ = (id) => document.getElementById(id);

async function getJSON(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error("Request failed: " + response.status);
  return response.json();
}

async function findPlaces(name) {
  const q = encodeURIComponent(name);
  const data = await getJSON("https://geocoding-api.open-meteo.com/v1/search?count=5&name=" + q);
  if (data.results) {
    return data.results.map((p) => ({
      label: [p.name, p.admin2, p.admin1, p.country].filter(Boolean).join(", "),
      lat: p.latitude, lon: p.longitude
    }));
  }
  // Backup search: OpenStreetMap, for smaller villages
  const osm = await getJSON("https://nominatim.openstreetmap.org/search?format=json&limit=5&q=" + q);
  return osm.map((p) => ({ label: p.display_name, lat: p.lat, lon: p.lon }));
}

async function showWeather(place) {
  $("places").replaceChildren();
  $("card").hidden = true;
  $("status").textContent = "Loading...";
  try {
    const data = await getJSON("https://api.open-meteo.com/v1/forecast?latitude=" + place.lat +
      "&longitude=" + place.lon + "&current=temperature_2m,relative_humidity_2m,wind_speed_10m");
    const w = data.current;
    $("place").textContent = place.label;
    $("temp").textContent = w.temperature_2m + " °C";
    $("humidity").textContent = w.relative_humidity_2m + " %";
    $("wind").textContent = w.wind_speed_10m + " km/h";
    $("card").hidden = false;
    $("status").textContent = "";
  } catch (error) {
    $("status").textContent = "Could not get weather. Check your internet and try again.";
  }
}

$("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  $("places").replaceChildren();
  $("card").hidden = true;
  $("status").textContent = "Searching...";
  try {
    const places = await findPlaces($("query").value.trim());
    if (!places.length) {
      $("status").textContent = "Place not found. Check the spelling or try a nearby town.";
      return;
    }
    $("status").textContent = "Select your place:";
    for (const place of places) {
      const button = document.createElement("button");
      button.textContent = place.label;
      button.onclick = () => showWeather(place);
      $("places").append(button);
    }
  } catch (error) {
    $("status").textContent = "Search failed. Check your internet and try again.";
  }
});
</script>
</body>
</html>
