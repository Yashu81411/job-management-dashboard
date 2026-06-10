<script setup>
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
  CategoryScale,
  LinearScale,
  BarElement
} from 'chart.js'

import { Pie, Bar } from 'vue-chartjs'
import axios from 'axios'
import { ref, onMounted } from 'vue'

ChartJS.register(
  ArcElement,
  Tooltip,
  Legend,
  CategoryScale,
  LinearScale,
  BarElement
)

const statusChart = ref(null)
const cityChart = ref(null)
const stateChart = ref(null)
defineEmits([
  'close'
])
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false
}

const getAnalytics = async () => {

  const response = await axios.get(
    'http://127.0.0.1:8000/analytics/'
  )

  const data = response.data

statusChart.value = {
  labels: Object.keys(data.status_distribution),

  datasets: [
    {
      data: Object.values(data.status_distribution),

      backgroundColor: [
        '#FF6384',
        '#36A2EB',
        '#FFCE56',
        '#4BC0C0',
        '#9966FF',
        '#FF9F40'
      ],

      borderWidth: 1
    }
  ]
}

cityChart.value = {
  labels: Object.keys(data.city_distribution),

  datasets: [
    {
      label: 'Jobs by City',
      data: Object.values(data.city_distribution),

      backgroundColor: '#36A2EB'
    }
  ]
}

 stateChart.value = {
  labels: Object.keys(data.state_distribution),

  datasets: [
    {
      label: 'Jobs by State',

      data: Object.values(
        data.state_distribution
      ),

      backgroundColor: '#4BC0C0'
    }
  ]
}

}

onMounted(() => {
  getAnalytics()
})
</script>

<template>

  <div class="overlay">

    <div class="modal">

      <div class="header">

        <h2>Analytics Dashboard</h2>

        <button @click="$emit('close')">
          X
        </button>

      </div>

      <!-- Charts -->

      <h3>Status Distribution</h3>
      <div class="chart-box">
      <Pie
        v-if="statusChart"
        :data="statusChart"
      />
      </div>

      <h3>Jobs By City</h3>
      <div class="chart-box">
      <Bar
        v-if="cityChart"
        :data="cityChart"
      />
      </div>

      <h3>Jobs By State</h3>
      <div class="chart-box">
      <Bar
        v-if="stateChart"
        :data="stateChart"
      />
      </div>

    </div>

  </div>

</template>


<style scoped>

.overlay{
  position: fixed;
  inset: 0;

  background: rgba(0,0,0,0.5);

  display: flex;
  justify-content: center;
  align-items: center;

  z-index: 9999;
}

.modal{
  width: 90%;
  max-width: 900px;
  max-height: 90vh;

  overflow-y: auto;

  background: white;
  color:black;
  box-shadow:0 10px 30px rgba(0,0,0,.15);
  padding: 20px;

  border-radius: 12px;
}

h2,h3{
  color:#222;
}

.header{
  display: flex;
  justify-content: space-between;
  align-items: center;

  margin-bottom: 20px;
}

.header button{
  padding: 8px 12px;
  cursor: pointer;
}

.chart-box{
  width: 100%;
  max-width: 500px;
  height: 190px;
  margin: 20px auto;
}
</style>