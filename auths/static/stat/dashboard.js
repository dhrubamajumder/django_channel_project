const dashboardSlug = document.getElementById('dashboard-slug').textContent.trim()
let user = document.getElementById('user').textContent.trim()
const submitBtn = document.getElementById('submit-btn')
const dataInput = document.getElementById('data-input')
const dataBox = document.getElementById('data-box')

// WebSocket
const socket = new WebSocket('ws://' + window.location.host + '/ws/' + dashboardSlug + '/');

socket.onmessage = function(e){
    const {sender, message} = JSON.parse(e.data)
    dataBox.innerHTML += `<p>${sender}: ${message}</p>`
};

// Send data
submitBtn.addEventListener('click', ()=> {
    const dataValue = dataInput.value
    socket.send(JSON.stringify({
        'message': dataValue,
        'sender': user,
    }));
    dataInput.value = ''  // clear input
})

// Chart.js
const ctx = document.getElementById('myChart').getContext("2d");
let chart;
const fetchChartData = async () => {
    try {
        const response = await fetch(chartURL) 
        if (!response.ok) throw new Error('Network error: ' + response.status)
        const data = await response.json()
        return data
    } catch(err) {
        console.error('Fetch chart failed:', err)
        return { chartData: [], chartLavels: [] }
    }
}

console.log(Chart)


const drawChart = async () => {
    const data = await fetchChartData()
    const { chartData, chartLavels } = data

    if (window.chart) window.chart.destroy() 

    const ctx = document.getElementById('myChart').getContext('2d')
    window.chart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: chartLavels,
            datasets: [{
                label: '% of contribution',
                data: chartData,
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { position: 'top' } }
        }
    })
}

drawChart()


// new Chart(ctx, {
//     type: 'bar',
//     data: {
//       labels: ['Red', 'Blue', 'Yellow', 'Green', 'Purple', 'Orange'],
//       datasets: [{
//         label: '# of Votes',
//         data: [12, 19, 3, 5, 2, 3],
//         borderWidth: 1
//       }]
//     },
//     options: {
//       scales: {
//         y: {
//           beginAtZero: true
//         }
//       }
//     }
//   });
