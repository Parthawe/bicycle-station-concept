const areas = {
  brakes: {
    title: "Brakes",
    note: "Tell the mechanic when you notice the change and whether it’s at the front, the back, or both.",
    call: "My brakes feel different. Can I bring the bike in for a check?",
  },
  gears: {
    title: "Shifting",
    note: "Mention whether the issue happens in one gear, on hills, or whenever you shift.",
    call: "My gears skip when I shift. Can I bring the bike in for a check?",
  },
  wheels: {
    title: "Wheels",
    note: "Mention which wheel is affected and whether you notice a flat, rubbing, or a wobble.",
    call: "I’m having an issue with my wheel. Can I bring the bike in for a check?",
  },
  tune: {
    title: "Tune-up",
    note: "The shop lists brake and gear adjustment, lubrication, wheel alignment and tire inspection in its tune-up. Parts are separate.",
    call: "I’d like a tune-up. What are the current price and turnaround?",
  },
};

const options = document.querySelector(".choices");
const title = document.querySelector("#area-title");
const note = document.querySelector("#area-note");
const call = document.querySelector("#call-note");
const label = document.querySelector(".part-label");
const details = document.querySelector(".explorer");
const canvas = details.querySelector("canvas");
const status = details.querySelector(".model-status");
const turn = details.querySelector(".turn");
let selected = "brakes";
let viewer;
let attempted = false;

function choose(area) {
  selected = area;
  const entry = areas[area];
  for (const button of options.querySelectorAll("button")) {
    button.setAttribute("aria-pressed", String(button.dataset.area === area));
  }
  title.textContent = entry.title;
  note.textContent = entry.note;
  call.textContent = "“" + entry.call + "”";
  label.textContent = entry.title;
  label.dataset.area = area;
  viewer?.highlight(area);
}

options.hidden = label.hidden = details.hidden = false;
choose(selected);
options.addEventListener("click", event => {
  const button = event.target.closest("[data-area]");
  if (button) choose(button.dataset.area);
});

details.addEventListener("toggle", async () => {
  viewer?.resize();
  if (!details.open || attempted) return;
  attempted = true;
  status.textContent = "Loading bicycle…";
  try {
    const { mountBike } = await import("./assets/viewer.js");
    canvas.hidden = false;
    viewer = await mountBike(canvas, new URL("./assets/bike.glb", import.meta.url));
    viewer.highlight(selected);
    turn.hidden = false;
    status.textContent = "Use Turn left or Turn right to inspect the model.";
  } catch {
    canvas.hidden = true;
    status.textContent = "The 3D model didn’t load. The illustration and repair notes are available above.";
  }
});

turn.addEventListener("click", event => {
  const button = event.target.closest("[data-turn]");
  if (button) viewer.rotate(Number(button.dataset.turn));
});
