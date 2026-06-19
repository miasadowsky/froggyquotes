/** Function that creates a card element using frog data, quote, and filter/theme */
export function createCard(frog, quote, filter) {

  // Create wrapper element for the card
  const card = document.createElement("div");
  card.className = "card-wrapper";
  
  // Variables for card design assets (background, overlay, backside)
  let base, overlay, back;

  //Filter logic
  if (frog.rareid === 3) {
    base = "Legendary.svg";
    overlay = "Legendary_overlay.svg";
    back = "Legendary_backside.svg";
  } else {
    base = `${filter}.svg`;
    overlay = `${filter}_overlay.svg`;
    back = `${filter}_backside.svg`;
  }

  const imagePath = `/static/assets/frogs/${frog.image}`;

  let isFlipped = false;

  //Card structure
  card.innerHTML = `
    <div class="card">

      <!-- FRONT -->
      <div class="front">

        <!-- BASE -->
        <img class="card-bg" src="/static/assets/cards/${base}" />

        <!-- FROG IMAGE -->
        <img class="frog-image" src="${imagePath}" />

        <!-- TEXT -->
        <div class="frog-name">${frog.name_de}</div>
        <div class="quote">"${quote}"</div>

        <!-- OVERLAY -->
        <img class="card-overlay" src="/static/assets/cards/${overlay}" />

      </div>

      <!-- BACK -->
      <div class="back">

        <img class="card-bg" src="/static/assets/cards/${back}" />

        <div class="back-text">
          <p><b>Habitat:</b> ${frog.habitat}</p>
          <p><b>Appearance:</b> ${frog.appearance}</p>
          <p><b>Size:</b> ${frog.size} cm</p>
          <p><b>Weight:</b> ${frog.weight} g</p>
          <p><b>Toxic:</b> ${frog.is_toxic ? "Yes" : "No"}</p>
        </div>

      </div>

    </div>
  `;

  // Select the inner card element (needed for flipping)
  const cardElement = card.querySelector(".card");

  //click event --> flipps front card to back
  cardElement.addEventListener("click", () => {
    isFlipped = !isFlipped;
    cardElement.classList.toggle("flipped");
  });

  return card;
}