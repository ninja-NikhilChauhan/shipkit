// The order page asks for news every 5 seconds until the order is delivered.
const status = document.getElementById("status");
async function refresh() {
  const response = await fetch(`/api/orders/${status.dataset.order}`);
  if (!response.ok) return;
  const order = await response.json();
  status.textContent = order.stage + (order.stage === "Delivered" ? "" : ` · arriving in ${order.minutes_left} min`);
  if (order.stage !== "Delivered") setTimeout(refresh, 5000);
}
setTimeout(refresh, 5000);
