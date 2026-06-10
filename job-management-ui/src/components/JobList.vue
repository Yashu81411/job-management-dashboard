<script setup>

import { ref, onMounted, watch } from 'vue'
import axios from 'axios'


import JobCard from './JobCard.vue'

const jobs = ref([])
const loading = ref(false)
const props = defineProps({
  search: String,
  status: String
})

const emit = defineEmits([
  'edit-job'
])

const duplicateJob = async (jobId) => {

  try {

    await axios.post(
      `http://127.0.0.1:8000/${jobId}/duplicate/`
    )

    getJobs()

  } catch(error) {

    console.log(error)

  }
}

const deleteJob = async (jobId) => {

  const confirmed = confirm(
    'Delete this job?'
  )

  if (!confirmed) {
    return
  }

  try {

    await axios.delete(
      `http://127.0.0.1:8000/${jobId}/delete/`
    )

    getJobs()

  } catch(error) {

    console.log(error)

  }
}

const getJobs = async () => {

  loading.value = true

  try {

        const response = await axios.get(
        'http://127.0.0.1:8000/',
        {
            params: {
            search: props.search,
            status: props.status
            }
        }
        )

    jobs.value = response.data.data

  } catch(error) {

    console.log(error)

  }

  loading.value = false
}

onMounted(() => {
  getJobs()
})

watch(
  () => [props.search, props.status],
  () => {
    getJobs()
  }
)

</script>

<template>

  <div v-if="loading">
    Loading...
  </div>

  <div
    v-else-if="jobs.length === 0"
    class="empty"
  >
    No Jobs Found
  </div>

  <div
    v-else
    class="grid"
  >

    <JobCard
      v-for="job in jobs"
      :key="job.id"
      :job="job"
      @delete-job="deleteJob"
      @duplicate-job="duplicateJob"
      @edit-job="emit('edit-job', $event)"
    />

  </div>

</template>

<style scoped>

.grid{
  display:grid;
  grid-template-columns:repeat(auto-fill,minmax(280px,1fr));
  gap:20px;
}

.empty{
  text-align:center;
  margin-top:50px;
}

</style>