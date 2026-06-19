import { createCard } from "./card.js";
import { API_BASE_URL } from "./config.js";

const btn = document.getElementById("generateBtn");
const container = document.getElementById("cardContainer");
const humidityDisplay = document.getElementById("humidityDisplay");

/**function getRandomHumidity() {
  return Math.floor(Math.random() * 100); // placeholder % --> unused function, but kept for testing
}*/

/** Fetch latest humidity value from API */
async function fetchHumidity() {
  try {
    // Request latest humidity from backend
    const res = await fetch(`${API_BASE_URL}/humidity/latest`);
    const data = await res.json();
    return data.humidity;
  } catch {
    return 0; // fallback
  }
}

  btn.addEventListener("click", async () => {
  container.innerHTML = "";
  
  // Get selected filter from dropdown and remove whitespace
  let filter = document.getElementById("filterSelect").value.trim();

  const themes = ["Happy", "Sad", "Motivational", "Silly"];

  // If user selected "Random", choose a random theme --> not working needs testing
  if (filter === "Random") {
    filter = themes[Math.floor(Math.random() * themes.length)];
  }

  let url = `${API_BASE_URL}/generate`;

  if (filter && filter !== "Random") {
    url += `?filter=${filter}`;
  }

  // Fetch frog + quote data from backend
  const res = await fetch(url);
  const data = await res.json();

  //const humidity = getRandomHumidity(); --> unused function, but kept for testing
  const humidity = await fetchHumidity();

  humidityDisplay.innerHTML = `
    Humidity: ${humidity}%
  `;

  // Create card with backend data and selected filter (theme)
  const card = createCard(data.frog, data.quote, filter);
  container.appendChild(card);
});