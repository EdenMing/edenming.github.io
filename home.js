const preview = document.querySelector(".wayfarer");
const choices = preview.querySelector(".route-options");
const buttons = [...choices.querySelectorAll("button")];
const description = preview.querySelector(".route-description");

function selectRoute(selected) {
  preview.dataset.route = selected.dataset.choice;
  description.textContent = selected.dataset.description;
  for (const button of buttons) {
    button.setAttribute("aria-pressed", String(button === selected));
  }
}

for (const button of buttons) {
  button.addEventListener("click", () => selectRoute(button));
}

selectRoute(buttons.find(button => button.getAttribute("aria-pressed") === "true"));
choices.hidden = false;
