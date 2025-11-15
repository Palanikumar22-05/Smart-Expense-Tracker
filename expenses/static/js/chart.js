document.addEventListener("DOMContentLoaded", function () {
  const ctx = document.getElementById("expenseChart");
  if (ctx) {
    new Chart(ctx, {
      type: "pie",
      data: {
        labels: categoryLabels,
        datasets: [{
          data: categoryData,
          borderWidth: 1,
        }],
      },
    });
  }
});
