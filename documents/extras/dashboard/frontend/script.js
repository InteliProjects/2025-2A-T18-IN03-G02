document.addEventListener("DOMContentLoaded", () => {
  // --- ELEMENTOS DO DOM ---
  const form = document.getElementById("prediction-form");
  const predictedDaysSpan = document.getElementById("predicted-days");
  const gaugeCanvas = document.getElementById("gaugeChart");
  const impactCanvas = document.getElementById("impactChart");
  const recommendationsList = document.getElementById("recommendations-list");
  const modelConfidenceP = document.getElementById("model-confidence");

  let gaugeChart;
  let impactChart;

  // --- FUNÇÃO DE CHAMADA À API (REAL OU SIMULADA) ---
  const callApi = async () => {
    // Pega os valores do formulário
    const valorBoleto = document.getElementById("valor-boleto").value;
    const dataEmissao = document.getElementById("data-emissao").value;
    const dataVencimento = document.getElementById("data-vencimento").value;
    const pagadorId = document.getElementById("pagador-id").value;
    const grupo = document.getElementById("grupo-boleto").value;
    const banco = document.getElementById("banco").value;

    try {
      const response = await fetch("http://127.0.0.1:8000/prever_atraso", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          vl_boleto: parseFloat(valorBoleto),
          data_emissao: dataEmissao,
          data_vencto: dataVencimento,
          pagador_inscricao_hash: pagadorId,
          grupo: grupo,
          banco: banco,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error("Erro ao chamar a API:", error);
      // Retorna um valor de erro para o frontend
      return {
        predictedDelay: -1,
        impacts: {},
        recommendations: [
          "Erro ao conectar com o servidor da API. Verifique se o backend está rodando.",
        ],
      };
    }
  };

  // --- FUNÇÕES DE ATUALIZAÇÃO DA UI ---
  const updateDashboard = (data) => {
    predictedDaysSpan.textContent = Math.round(data.predictedDelay);
    updateGaugeChart(data.predictedDelay);
    updateImpactChart(data.impacts);

    recommendationsList.innerHTML = "";
    if (data.recommendations && data.recommendations.length > 0) {
      data.recommendations.forEach((rec) => {
        const li = document.createElement("li");
        li.textContent = rec;
        recommendationsList.appendChild(li);
      });
    }
  };

  const updateGaugeChart = (value) => {
    const percentage = Math.min(value / 30, 1);
    gaugeChart.data.datasets[0].data = [
      percentage * 100,
      100 - percentage * 100,
    ];

    // Cores baseadas no novo design
    if (value <= 3) {
      gaugeChart.data.datasets[0].backgroundColor = ["#28A745", "#F8F9FA"]; // Verde
    } else if (value <= 15) {
      gaugeChart.data.datasets[0].backgroundColor = ["#FFC107", "#F8F9FA"]; // Amarelo
    } else {
      gaugeChart.data.datasets[0].backgroundColor = ["#DC3545", "#F8F9FA"]; // Vermelho
    }
    gaugeChart.update();
  };

  const updateImpactChart = (impacts) => {
    impactChart.data.labels = Object.keys(impacts);
    impactChart.data.datasets[0].data = Object.values(impacts);
    impactChart.update();
  };

  // --- FUNÇÕES DE INICIALIZAÇÃO ---
  const createInitialCharts = () => {
    const gaugeCtx = gaugeCanvas.getContext("2d");
    gaugeChart = new Chart(gaugeCtx, {
      type: "doughnut",
      data: {
        datasets: [
          {
            data: [23, 77],
            backgroundColor: ["#FFC107", "#F8F9FA"],
            borderWidth: 0,
          },
        ],
      },
      options: {
        circumference: 180,
        rotation: 270,
        cutout: "75%",
        responsive: true,
        plugins: { tooltip: { enabled: false } },
      },
    });

    const impactCtx = impactCanvas.getContext("2d");
    impactChart = new Chart(impactCtx, {
      type: "bar",
      data: {
        labels: ["Histórico Pagador", "Valor", "Prazo"],
        datasets: [
          {
            data: [0.28, 0.08, 0.07],
            backgroundColor: "#6C50F0",
            borderRadius: 4,
          },
        ],
      },
      options: {
        indexAxis: "y",
        responsive: true,
        plugins: { legend: { display: false }, tooltip: { enabled: false } },
        scales: {
          x: {
            beginAtZero: true,
            grid: { color: "#E9ECEF" },
            ticks: { color: "#8A92A6" },
          },
          y: { grid: { display: false }, ticks: { color: "#8A92A6" } },
        },
      },
    });
  };

  // --- EVENT LISTENER ---
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = await callApi();
    updateDashboard(data);
  });

  // --- INICIALIZAÇÃO ---
  createInitialCharts();
});
