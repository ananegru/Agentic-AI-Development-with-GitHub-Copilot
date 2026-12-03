const form = document.getElementById("track-form");
const input = document.getElementById("tracking-id");
const errorEl = document.getElementById("error");
const result = document.getElementById("result");

const STATUS_LABELS = {
  registered: "Registered",
  in_transit: "In transit",
  out_for_delivery: "Out for delivery",
  delivered: "Delivered",
  exception: "Exception",
};

function setText(id, value) {
  document.getElementById(id).textContent = value;
}

function showError(message) {
  errorEl.textContent = message;
  errorEl.hidden = false;
  result.hidden = true;
}

function render(parcel) {
  errorEl.hidden = true;
  setText("result-title", parcel.tracking_id);
  setText("recipient", parcel.recipient_name);
  setText("destination", `${parcel.postcode} ${parcel.destination_city}`);
  setText("service", parcel.service);
  const badge = document.getElementById("status");
  badge.textContent = STATUS_LABELS[parcel.status] ?? parcel.status;
  badge.dataset.status = parcel.status;

  const timeline = document.getElementById("timeline");
  timeline.replaceChildren(
    ...parcel.events.map((event) => {
      const li = document.createElement("li");
      const when = new Date(event.occurred_at).toLocaleString("nl-NL");
      li.textContent = `${when} · ${event.location} · ${event.description}`;
      return li;
    }),
  );
  result.hidden = false;
}

async function track(trackingId) {
  const response = await fetch(`/api/parcels/${encodeURIComponent(trackingId)}`);
  if (response.status === 404) {
    showError(`No parcel found for "${trackingId}".`);
    return;
  }
  if (!response.ok) {
    showError("Something went wrong. Please try again.");
    return;
  }
  render(await response.json());
}

async function loadRecent() {
  const response = await fetch("/api/parcels?limit=5");
  const parcels = await response.json();
  document.getElementById("recent").replaceChildren(
    ...parcels.map((parcel) => {
      const li = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      button.className = "link";
      button.textContent = `${parcel.tracking_id} — ${STATUS_LABELS[parcel.status]}`;
      button.addEventListener("click", () => {
        input.value = parcel.tracking_id;
        track(parcel.tracking_id);
      });
      li.append(button);
      return li;
    }),
  );
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const trackingId = input.value.trim();
  if (trackingId) track(trackingId);
});

loadRecent();
