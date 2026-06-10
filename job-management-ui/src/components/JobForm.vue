<script setup>
import { reactive, watch } from 'vue'
import axios from 'axios'
import { ref } from 'vue'

const preview = ref(null)
const errors = reactive({})

const submitForm = async () => {
  Object.keys(errors).forEach(key => delete errors[key])
  try {
    const formData = new FormData()
    formData.append('title', form.title)
    formData.append('status', JSON.stringify(form.status))
    formData.append('category', JSON.stringify(form.category))
    formData.append('address', form.address)
    formData.append('city', form.city)
    formData.append('state', form.state)
    formData.append('start_date', form.start_date)
    formData.append('end_date', form.end_date)
    formData.append('description', form.description)
    if (form.profile_picture) {
      formData.append('profile_picture', form.profile_picture)
    }

    let response
    if (props.job?.id) {
      console.log('EDIT MODE')
      response = await axios.post(`http://127.0.0.1:8000/${props.job.id}/update/`, formData)
    } else {
      response = await axios.post('http://127.0.0.1:8000/create/', formData)
    }

    console.log(response.data)
    Object.keys(errors).forEach(key => delete errors[key])

    form.title = ''
    form.status = []
    form.category = []
    form.address = ''
    form.city = ''
    form.state = ''
    form.start_date = ''
    form.end_date = ''
    form.description = ''
    form.profile_picture = null
    preview.value = null

    emit('job-created')
    emit('close')
  } catch (error) {
    if (error.response?.data?.errors) {
      Object.assign(errors, error.response.data.errors)
    }
  }
}

const props = defineProps({
  show: Boolean,
  job: Object
})

const emit = defineEmits(['close', 'job-created'])

const handleImage = (event) => {
  form.profile_picture = event.target.files[0]
  preview.value = URL.createObjectURL(event.target.files[0])
}

const form = reactive({
  title: '',
  status: [],
  category: [],
  address: '',
  city: '',
  state: '',
  start_date: '',
  end_date: '',
  description: '',
  profile_picture: null
})

watch(
  () => props.job,
  (job) => {
    if (!job) {
      form.title = ''
      form.status = []
      form.category = []
      form.address = ''
      form.city = ''
      form.state = ''
      form.start_date = ''
      form.end_date = ''
      form.description = ''
      form.profile_picture = null
      preview.value = null
      return
    }
    form.title = job.title
    form.status = job.status
    form.category = job.category
    form.address = job.address
    form.city = job.city
    form.state = job.state
    form.start_date = job.start_date
    form.end_date = job.end_date
    form.description = job.description
    preview.value = job.profile_picture ? `http://127.0.0.1:8000${job.profile_picture}` : null
  },
  { immediate: true }
)
</script>

<template>
  <Transition name="overlay-fade">
    <div v-if="show" class="overlay" @click.self="emit('close')">
      <Transition name="modal-slide">
        <div class="modal" role="dialog" aria-modal="true">

          <div class="modal-header">
            <div class="header-left">
              <div class="header-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>
                </svg>
              </div>
              <div>
                <h2>{{ props.job ? 'Edit job' : 'Post a job' }}</h2>
                <p class="header-sub">{{ props.job ? 'Update the listing details below' : 'Fill in the details to create a new listing' }}</p>
              </div>
            </div>
            <button class="close-btn" @click="emit('close')" aria-label="Close">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round">
                <path d="M18 6L6 18M6 6l12 12"/>
              </svg>
            </button>
          </div>

          <form @submit.prevent="submitForm" class="modal-body">

            <section class="form-section">
              <h3 class="section-label">Basic info</h3>

              <div class="field">
                <label class="field-label">Job title</label>
                <input v-model="form.title" type="text" placeholder="e.g. Senior Product Designer" :class="{ 'input-error': errors.title }" />
                <p v-if="errors.title" class="error-msg">{{ errors.title }}</p>
              </div>

              <div class="field-row">
                <div class="field">
                  <label class="field-label">Status</label>
                  <div class="checkbox-group">
                    <label v-for="opt in ['Draft','Requested','Posted','Filled']" :key="opt" class="check-item" :class="{ active: form.status.includes(opt) }">
                      <input type="checkbox" :value="opt" v-model="form.status" />
                      <span>{{ opt }}</span>
                    </label>
                  </div>
                  <p v-if="errors.status" class="error-msg">{{ errors.status }}</p>
                </div>

                <div class="field">
                  <label class="field-label">Category</label>
                  <div class="checkbox-group">
                    <label v-for="opt in ['Full-time','Part-time','Intern']" :key="opt" class="check-item" :class="{ active: form.category.includes(opt) }">
                      <input type="checkbox" :value="opt" v-model="form.category" />
                      <span>{{ opt }}</span>
                    </label>
                  </div>
                  <p v-if="errors.category" class="error-msg">{{ errors.category }}</p>
                </div>
              </div>
            </section>

            <div class="divider"></div>

            <section class="form-section">
              <h3 class="section-label">Location</h3>

              <div class="field">
                <label class="field-label">Street address</label>
                <textarea v-model="form.address" placeholder="123 Main St, Suite 400" rows="2" :class="{ 'input-error': errors.address }"></textarea>
                <p v-if="errors.address" class="error-msg">{{ errors.address }}</p>
              </div>

              <div class="field-row">
                <div class="field">
                  <label class="field-label">City</label>
                  <input v-model="form.city" type="text" placeholder="San Francisco" :class="{ 'input-error': errors.city }" />
                  <p v-if="errors.city" class="error-msg">{{ errors.city }}</p>
                </div>
                <div class="field field--narrow">
                  <label class="field-label">State</label>
                  <input v-model="form.state" type="text" placeholder="CA" :class="{ 'input-error': errors.state }" />
                  <p v-if="errors.state" class="error-msg">{{ errors.state }}</p>
                </div>
              </div>
            </section>

            <div class="divider"></div>

            <section class="form-section">
              <h3 class="section-label">Dates</h3>

              <div class="field-row">
                <div class="field">
                  <label class="field-label">Start date</label>
                  <input v-model="form.start_date" type="date" :class="{ 'input-error': errors.start_date }" />
                  <p v-if="errors.start_date" class="error-msg">{{ errors.start_date }}</p>
                </div>
                <div class="field">
                  <label class="field-label">End date</label>
                  <input v-model="form.end_date" type="date" :class="{ 'input-error': errors.end_date }" />
                  <p v-if="errors.end_date" class="error-msg">{{ errors.end_date }}</p>
                </div>
              </div>
              <p v-if="errors.date" class="error-msg">{{ errors.date }}</p>
            </section>

            <div class="divider"></div>

            <section class="form-section">
              <h3 class="section-label">Details</h3>

              <div class="field">
                <label class="field-label">Description</label>
                <textarea v-model="form.description" placeholder="Describe responsibilities, requirements, and what makes this role exciting…" rows="5" :class="{ 'input-error': errors.description }"></textarea>
                <p v-if="errors.description" class="error-msg">{{ errors.description }}</p>
              </div>

              <div class="field">
                <label class="field-label">Cover image</label>
                <label class="file-drop" :class="{ 'has-preview': preview }">
                  <input type="file" accept="image/*" @change="handleImage" class="file-input" />
                  <template v-if="!preview">
                    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="upload-icon">
                      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/>
                    </svg>
                    <span class="upload-text">Click to upload an image</span>
                    <span class="upload-hint">PNG, JPG, WEBP up to 10 MB</span>
                  </template>
                  <template v-else>
                    <img :src="preview" class="preview-img" alt="Cover preview" />
                    <span class="preview-change">Click to change</span>
                  </template>
                </label>
              </div>
            </section>

            <div class="modal-footer">
              <button type="button" class="btn-secondary" @click="emit('close')">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ props.job ? 'Save changes' : 'Post job' }}
              </button>
            </div>

          </form>
        </div>
      </Transition>
    </div>
  </Transition>
</template>

<style scoped>
/* Transitions */
.overlay-fade-enter-active,
.overlay-fade-leave-active { transition: opacity 0.2s ease; }
.overlay-fade-enter-from,
.overlay-fade-leave-to { opacity: 0; }

.modal-slide-enter-active { transition: transform 0.25s cubic-bezier(0.34,1.56,0.64,1), opacity 0.2s ease; }
.modal-slide-leave-active { transition: transform 0.2s ease, opacity 0.15s ease; }
.modal-slide-enter-from { transform: translateY(24px); opacity: 0; }
.modal-slide-leave-to { transform: translateY(12px); opacity: 0; }

/* Overlay */
.overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.45);
  backdrop-filter: blur(2px);
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 24px 16px;
  z-index: 9999;
  overflow-y: auto;
}

/* Modal shell */
.modal {
  width: 100%;
  max-width: 640px;
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 8px 40px rgba(0,0,0,0.14), 0 2px 8px rgba(0,0,0,0.08);
  overflow: hidden;
  margin: auto;
}

/* Header */
.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px 24px;
  border-bottom: 1px solid #f0f0f0;
  gap: 12px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-icon {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  background: #f0f4ff;
  color: #4f6ef7;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.modal-header h2 {
  font-size: 16px;
  font-weight: 600;
  color: #111827;
  margin: 0;
  line-height: 1.3;
}

.header-sub {
  font-size: 12px;
  color: #9ca3af;
  margin: 2px 0 0;
}

.close-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: none;
  background: transparent;
  color: #9ca3af;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background 0.15s, color 0.15s;
  flex-shrink: 0;
}
.close-btn:hover { background: #f3f4f6; color: #374151; }

/* Body */
.modal-body {
  padding: 0;
  max-height: calc(100vh - 140px);
  overflow-y: auto;
}

/* Sections */
.form-section {
  padding: 20px 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.section-label {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  color: #9ca3af;
  margin: 0;
}

.divider {
  height: 1px;
  background: #f3f4f6;
  margin: 0;
}

/* Fields */
.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.field-row {
  display: flex;
  gap: 12px;
}

.field-row .field { flex: 1; }
.field--narrow { max-width: 120px; flex: 0 0 120px !important; }

.field-label {
  font-size: 13px;
  font-weight: 500;
  color: #374151;
}

/* Inputs */
.field input[type="text"],
.field input[type="date"],
.field textarea {
  width: 100%;
  padding: 9px 12px;
  font-size: 14px;
  font-family: inherit;
  color: #111827;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  outline: none;
  transition: border-color 0.15s, box-shadow 0.15s;
  box-sizing: border-box;
  resize: vertical;
}

.field input:focus,
.field textarea:focus {
  border-color: #4f6ef7;
  box-shadow: 0 0 0 3px rgba(79,110,247,0.1);
}

.field input::placeholder,
.field textarea::placeholder { color: #d1d5db; }

.input-error {
  border-color: #ef4444 !important;
}
.input-error:focus {
  box-shadow: 0 0 0 3px rgba(239,68,68,0.1) !important;
}

.error-msg {
  font-size: 12px;
  color: #ef4444;
  margin: 0;
}

/* Checkbox group (replaces multi-select) */
.checkbox-group {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.check-item {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border: 1px solid #e5e7eb;
  border-radius: 20px;
  font-size: 13px;
  color: #374151;
  cursor: pointer;
  transition: all 0.15s;
  user-select: none;
  background: #ffffff;
}

.check-item input[type="checkbox"] { display: none; }

.check-item:hover {
  border-color: #4f6ef7;
  color: #4f6ef7;
}

.check-item.active {
  background: #f0f4ff;
  border-color: #4f6ef7;
  color: #4f6ef7;
  font-weight: 500;
}

/* File drop */
.file-drop {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 28px 20px;
  border: 1.5px dashed #e5e7eb;
  border-radius: 10px;
  cursor: pointer;
  transition: border-color 0.15s, background 0.15s;
  gap: 6px;
  text-align: center;
  background: #fafafa;
  position: relative;
  min-height: 100px;
}

.file-drop:hover {
  border-color: #4f6ef7;
  background: #f5f7ff;
}

.file-drop.has-preview {
  padding: 12px;
  border-style: solid;
  border-color: #e5e7eb;
}

.file-input {
  position: absolute;
  inset: 0;
  opacity: 0;
  cursor: pointer;
  width: 100%;
  height: 100%;
}

.upload-icon { color: #9ca3af; }
.upload-text { font-size: 13px; font-weight: 500; color: #374151; }
.upload-hint { font-size: 12px; color: #9ca3af; }

.preview-img {
  width: 100%;
  max-height: 160px;
  object-fit: cover;
  border-radius: 8px;
  display: block;
}

.preview-change {
  font-size: 12px;
  color: #6b7280;
  margin-top: 6px;
}

/* Footer */
.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  padding: 16px 24px;
  border-top: 1px solid #f0f0f0;
  background: #fafafa;
}

.btn-secondary {
  padding: 9px 18px;
  font-size: 14px;
  font-weight: 500;
  font-family: inherit;
  color: #374151;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.15s, border-color 0.15s;
}
.btn-secondary:hover { background: #f3f4f6; border-color: #d1d5db; }

.btn-primary {
  padding: 9px 20px;
  font-size: 14px;
  font-weight: 600;
  font-family: inherit;
  color: #ffffff;
  background: #4f6ef7;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.15s, transform 0.1s;
}
.btn-primary:hover { background: #3b5bf5; }
.btn-primary:active { transform: scale(0.98); }

/* Responsive */
@media (max-width: 600px) {
  .overlay { padding: 0; align-items: flex-end; }
  .modal { border-radius: 16px 16px 0 0; max-width: 100%; margin: 0; }
  .field-row { flex-direction: column; }
  .field--narrow { max-width: none; flex: 1 !important; }
}
</style>