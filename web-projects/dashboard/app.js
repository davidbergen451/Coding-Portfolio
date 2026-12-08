// ==========================================
// PART 1: PUBLIC API FETCH (Open-Meteo)
// ==========================================
const citySelect = document.getElementById("citySelect");
const refreshBtn = document.getElementById("refreshBtn");
const weatherOutput = document.getElementById("weatherOutput");

async function fetchWeather() {
  const [lat, lon] = citySelect.value.split(",");
  const cityName = citySelect.options[citySelect.selectedIndex].text;

  weatherOutput.innerHTML = "Fetching live data...";

  try {
    const url = `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current_weather=true`;
    const response = await fetch(url);

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const data = await response.json();
    const current = data.current_weather;

    weatherOutput.innerHTML = `
      <strong style="color: #cda434;">${cityName}</strong><br>
      Temperature: <strong>${current.temperature}&deg;C</strong><br>
      Wind Speed: <strong>${current.windspeed} km/h</strong><br>
      Updated: ${new Date(current.time).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
    `;
  } catch (error) {
    weatherOutput.innerHTML = `<span class="error">Failed to load weather: ${error.message}</span>`;
  }
}

citySelect.addEventListener("change", fetchWeather);
refreshBtn.addEventListener("click", fetchWeather);


// ==========================================
// PART 2: SALES_DATA.CSV PARSER & CHART
// ==========================================
const rawSalesCSV = `OrderID,Date,Product,Region,Quantity,UnitPrice
1001,2026-01-05,Laptop,Ontario,2,950
1002,2026-01-08,Monitor,Ontario,3,240
1003,2026-01-12,Keyboard,Quebec,5,75
1004,2026-01-18,Laptop,Alberta,1,950
1005,2026-02-03,Mouse,Ontario,8,35
1006,2026-02-10,Monitor,Quebec,4,240
1007,2026-02-15,Laptop,Quebec,2,950
1008,2026-02-21,Keyboard,Alberta,6,75
1009,2026-03-02,Monitor,Ontario,5,240
1010,2026-03-07,Mouse,Alberta,10,35
1011,2026-03-14,Laptop,Ontario,3,950
1012,2026-03-20,Keyboard,Quebec,7,75
1013,2026-04-04,Monitor,Alberta,3,240
1014,2026-04-11,Mouse,Quebec,9,35
1015,2026-04-19,Laptop,Alberta,2,950
1016,2026-05-06,Keyboard,Ontario,8,75
1017,2026-05-13,Monitor,Quebec,6,240
1018,2026-05-22,Mouse,Ontario,12,35
1019,2026-06-03,Laptop,Quebec,1,950
1020,2026-06-17,Monitor,Ontario,4,240`;

function parseAndAggregateSales(csvText) {
  const lines = csvText.trim().split("\n");
  const monthNames = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const monthlyTotals = {};

  for (let i = 1; i < lines.length; i++) {
    const [orderId, dateStr, product, region, qty, unitPrice] = lines[i].split(",");
    const monthIndex = parseInt(dateStr.split("-")[1], 10) - 1;
    const monthLabel = monthNames[monthIndex];
    const revenue = Number(qty) * Number(unitPrice);

    monthlyTotals[monthLabel] = (monthlyTotals[monthLabel] || 0) + revenue;
  }

  return {
    labels: Object.keys(monthlyTotals),
    values: Object.values(monthlyTotals)
  };
}

function renderSalesChart() {
  const { labels, values } = parseAndAggregateSales(rawSalesCSV);
  const canvas = document.getElementById("salesChart");
  const ctx = canvas.getContext("2d");

  const width = canvas.width;
  const height = canvas.height;
  const padLeft = 56;
  const padRight = 20;
  const padTop = 36;
  const padBottom = 36;

  const chartW = width - padLeft - padRight;
  const chartH = height - padTop - padBottom;
  const maxVal = Math.ceil(Math.max(...values) / 1000) * 1000;

  ctx.clearRect(0, 0, width, height);
  ctx.font = "12px Inter, sans-serif";

  // Legend
  ctx.fillStyle = "#cda434";
  ctx.fillRect(padLeft, 11, 12, 12);
  ctx.fillStyle = "#f3ead9";
  ctx.fillText("Monthly Sales Revenue (Quantity × UnitPrice)", padLeft + 18, 21);

  // Horizontal grid lines & Y-axis labels
  const steps = 5;
  for (let i = 0; i <= steps; i++) {
    const val = (maxVal / steps) * i;
    const y = padTop + chartH - (val / maxVal) * chartH;

    ctx.strokeStyle = "rgba(243, 234, 217, 0.12)";
    ctx.beginPath();
    ctx.moveTo(padLeft, y);
    ctx.lineTo(width - padRight, y);
    ctx.stroke();

    ctx.fillStyle = "#b8b0a0";
    ctx.textAlign = "right";
    ctx.fillText(`$${val.toLocaleString()}`, padLeft - 8, y + 4);
  }

  // Bars & X-axis labels
  const slotWidth = chartW / labels.length;
  const barWidth = Math.min(36, slotWidth * 0.55);

  labels.forEach((label, idx) => {
    const center = padLeft + slotWidth * idx + slotWidth / 2;
    const val = values[idx];
    const barH = (val / maxVal) * chartH;
    const barX = center - barWidth / 2;
    const barY = padTop + chartH - barH;

    // Warm gold bar
    ctx.fillStyle = "#cda434";
    ctx.fillRect(barX, barY, barWidth, barH);

    // Value label above bar
    ctx.fillStyle = "#f3ead9";
    ctx.textAlign = "center";
    ctx.font = "11px Inter, sans-serif";
    ctx.fillText(`$${val.toLocaleString()}`, center, barY - 6);

    // Month label on X-axis
    ctx.fillStyle = "#b8b0a0";
    ctx.font = "12px Inter, sans-serif";
    ctx.fillText(label, center, height - 12);
  });
}

// Initialize both widgets on page load
fetchWeather();
renderSalesChart();
