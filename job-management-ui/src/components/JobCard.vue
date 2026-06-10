<script setup>
defineProps({
  job: Object
})
const emit = defineEmits([
  'delete-job',
  'duplicate-job',
  'edit-job'
])
</script>

<template>
  <div class="card">

    <div class="image">
      <img
        v-if="job.profile_picture"
        :src="`http://127.0.0.1:8000${job.profile_picture}`"
        alt=""
      >
      <div v-else class="no-image">
        <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg>
        <span>No Image</span>
      </div>

      <div class="image-badges">
        <span class="badge badge--status">{{ job.status }}</span>
        <span class="badge badge--category">{{ job.category }}</span>
      </div>
    </div>

    <div class="content">

      <h3>{{ job.title }}</h3>
      <p class="description">{{ job.description }}</p>

      <div class="location">
        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
        <div>
          <p class="location-address">{{ job.address }}</p>
          <p class="location-city">{{ job.city }}, {{ job.state }}</p>
        </div>
      </div>

      <div class="buttons">
        <button class="btn btn--edit" @click="emit('edit-job', job)">
          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>
          Edit
        </button>
        <button class="btn btn--delete" @click="emit('delete-job', job.id)">
          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6"/><path d="M14 11v6"/><path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/></svg>
          Delete
        </button>
        <button class="btn btn--duplicate" @click="emit('duplicate-job', job.id)">
          <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
          Duplicate
        </button>
      </div>

    </div>
  </div>
</template>

<style scoped>
.card {
  background: white;
  border-radius: 16px;
  border: 1px solid #f0f0f0;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
  transition: transform 0.22s ease, box-shadow 0.22s ease;
}

.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

/* ── Image ── */
.image {
  position: relative;
  height: 180px;
  background: #f5f5f5;
  overflow: hidden;
}

.image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.35s ease;
}

.card:hover .image img {
  transform: scale(1.04);
}

.no-image {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: #bbb;
  font-size: 12px;
}

/* ── Badges on image ── */
.image-badges {
  position: absolute;
  top: 10px;
  right: 10px;
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  justify-content: flex-end;
}

.badge {
  font-size: 11px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 999px;
  letter-spacing: 0.02em;
  white-space: nowrap;
}

.badge--status {
  background: #dcfce7;
  color: #15803d;
}

.badge--category {
  background: #dbeafe;
  color: #1d4ed8;
}

/* ── Content ── */
.content {
  padding: 14px 16px 16px;
}

.content h3 {
  margin: 0 0 5px;
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.description {
  margin: 0 0 12px;
  font-size: 13px;
  color: #64748b;
  line-height: 1.55;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* ── Location ── */
.location {
  display: flex;
  align-items: flex-start;
  gap: 7px;
  background: #f8fafc;
  border-radius: 8px;
  padding: 9px 11px;
  margin-bottom: 14px;
  color: #94a3b8;
}

.location svg {
  margin-top: 3px;
  flex-shrink: 0;
}

.location-address {
  margin: 0;
  font-size: 12px;
  color: #475569;
  font-weight: 500;
}

.location-city {
  margin: 1px 0 0;
  font-size: 11px;
  color: #94a3b8;
}

/* ── Buttons ── */
.buttons {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 7px;
}

.btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  padding: 8px 6px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  border: 1px solid #e2e8f0;
  background: white;
  color: #334155;
  transition: background 0.15s, transform 0.1s;
}

.btn:hover {
  background: #f1f5f9;
}

.btn:active {
  transform: scale(0.96);
}

.btn--delete {
  color: #dc2626;
  border-color: #fecaca;
}

.btn--delete:hover {
  background: #fff5f5;
}
</style>