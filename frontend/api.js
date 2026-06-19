import { API_BASE_URL } from "./config.js";

// Fetch all frogs from backend API
export async function fetchFrogs() {
  try {
    // Send GET request to /frogs endpoint
    const res = await fetch(`${API_BASE_URL}/frogs`);
    return await res.json();
  } catch {
    // If request fails, return fallback data
    return fallbackFrogs();
  }
}

// Fetch all quotes from backend API
export async function fetchQuotes() {
  try {
    // Send GET request to /quotes endpoint
    const res = await fetch(`${API_BASE_URL}/quotes`);
    return await res.json();
  } catch {
    // If request fails, return fallback data
    return fallbackQuotes();
  }
}

// FALLBACK DATA
// Returns example frog data if API is not reachable
function fallbackFrogs() {
  return [
    { name_de: "Desert Rain Frog", rareid: 2, humidid: 1 },
    { name_de: "Mittwochsfrosch", rareid: 3, humidid: 2 }
  ];
}

// Returns example quotes if API is not reachable
function fallbackQuotes() {
  return [
    { quote: "Stay happy!", filter: "Happy" },
    { quote: "You got this!", filter: "Motivational" }
  ];
}