const ctx =
document.getElementById('alertChart');

new Chart(ctx, {

    type: 'bar',

    data: {

        labels: [

            'Critical',
            'High',
            'Medium'

        ],

        datasets: [{

            label: 'Threats',

            data: [

                3,
                5,
                2

            ]

        }]
    },

    options: {

        responsive: true
    }
});