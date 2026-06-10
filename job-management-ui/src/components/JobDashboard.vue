<script setup>
import { ref } from 'vue'
import JobList from './JobList.vue'
import JobForm from './JobForm.vue'
import AnalyticsDashboard from './AnalyticsDashboard.vue'

const showForm = ref(false)
const search = ref('')
const status = ref('')
const refreshKey = ref(0)
const showAnalytics = ref(false)

const selectedJob = ref(null)

const openCreate = () => {

  selectedJob.value = null

  showForm.value = true
}

const openEdit = (job) => {

  selectedJob.value = job

  showForm.value = true
}

const refreshJobs = () => {
  refreshKey.value++
}

const closeForm = () => {

  showForm.value = false

  selectedJob.value = null
}

</script>

<template>

  <div class="dashboard">

    <div class="header">

      <h1>Job Dashboard</h1>

      <div class="actions">

        <input
          v-model="search"
          type="text"
          placeholder="Search jobs..."
        />

        <select v-model="status">

          <option value="">
            All Status
          </option>

          <option value="Draft">
            Draft
          </option>

          <option value="Requested">
            Requested
          </option>

          <option value="Posted">
            Posted
          </option>

          <option value="Filled">
            Filled
          </option>

        </select>

        <JobForm
        :show="showForm"
        :job="selectedJob"
        @close="closeForm"
        @job-created="refreshJobs"
        />

        <button class="primary-btn" @click="openCreate">
          Post Job
        </button>

        <button class="primary-btn" @click="showAnalytics=true">
            Analytics
        </button>

      </div>

    </div>

    <JobList
    :key="refreshKey"
    :search="search"
    :status="status"
    @edit-job="openEdit"
    />

    <AnalyticsDashboard
    v-if="showAnalytics"
    @close="showAnalytics = false"
    />


  </div>

</template>

<style scoped>

.dashboard{
  min-height:100vh;
  background:#f8fafc;
  padding:32px;
}

.header{
  background:white;
  border-radius:20px;
  padding:24px;
  margin-bottom:24px;
  box-shadow:0 4px 20px rgba(0,0,0,.06);
}

.header h1{
  font-size:32px;
  font-weight:700;
  color:#0f172a;
}

.header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:20px;
}

.actions input,
.actions select{
  height:44px;
  border:1px solid #e2e8f0;
  border-radius:12px;
  padding:0 14px;
  background:white;
  transition:.2s;
}

.actions input:focus,
.actions select:focus{
  outline:none;
  border-color:#3b82f6;
  box-shadow:0 0 0 4px rgba(59,130,246,.1);
}

button{
  border:none;
  border-radius:12px;
  padding:12px 18px;
  font-weight:600;
  cursor:pointer;
  transition:.25s;
}

button:hover{
  transform:translateY(-2px);
}

.actions{
  display:flex;
  gap:10px;
}

input,
select{
  padding:10px;
}

button{
  padding:10px 15px;
}
@media (max-width: 768px){

  .header{
    flex-direction:column;
    align-items:stretch;
    gap:15px;
  }

  .actions{
    flex-direction:column;
    width:100%;
  }

  .actions input,
  .actions select,
  .actions button{
    width:100%;
  }

}
</style>