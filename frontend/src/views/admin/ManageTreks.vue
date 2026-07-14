<template>
  <div class="dashboard-layout" id="admin-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="admin-sidebar">
      <!-- Sidebar Header -->
      <div class="sidebar-header">
        <div class="logo-container">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="brand-title">TrekMate</h5>
          <span class="portal-badge">Admin Panel</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav">
        <ul class="sidebar-menu">
          <li class="menu-item">
            <router-link to="/admin/dashboard" class="sidebar-link">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/treks" class="sidebar-link active">
              <i class="bi bi-map-fill"></i>
              <span>Manage Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/staff" class="sidebar-link">
              <i class="bi bi-person-badge-fill"></i>
              <span>Trek Staff</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/users" class="sidebar-link">
              <i class="bi bi-people-fill"></i>
              <span>Trekkers</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/bookings" class="sidebar-link">
              <i class="bi bi-calendar-check-fill"></i>
              <span>Bookings</span>
            </router-link>
          </li>
        </ul>
      </nav>

      <!-- Logout Button -->
      <div class="sidebar-footer">
        <button class="logout-button" @click="handleLogout" id="btn-logout">
          <i class="bi bi-box-arrow-right"></i>
          <span>Logout</span>
        </button>
      </div>
    </aside>

    <!-- Main Content Area -->
    <main class="main-content" id="admin-main-content">
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <h1 class="page-title">Manage Treks</h1>
          <p class="page-subtitle">Design routes, launch new expeditions, assign staff, and open bookings.</p>
        </div>
        <div class="profile-pill">
          <div class="profile-avatar">
            A
          </div>
          <div class="profile-info">
            <div class="profile-name">Administrator</div>
            <div class="profile-role">Admin Panel</div>
          </div>
        </div>
      </header>

      <!-- Action Area Header -->
      <div class="action-header-block mb-4">
        <h4 class="fw-bold text-dark m-0">Trek Directory</h4>
        <button class="btn btn-add-new-trek" @click="showForm = !showForm">
          {{ showForm ? 'Cancel' : '+ Add New Trek' }}
        </button>
      </div>

      <!-- Create Trek Form Card -->
      <div v-if="showForm" class="trek-form-card mb-4">
        <div class="card-header bg-white border-0 pt-4 px-4 pb-0">
          <h5 class="fw-bold text-dark m-0">Create New Trek Route</h5>
        </div>
        <div class="card-body p-4">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="form-label-custom">Trek Name</label>
              <input type="text" class="form-control" v-model="newTrek.name" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Location</label>
              <input type="text" class="form-control" v-model="newTrek.location" />
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">Difficulty</label>
              <select class="form-select" v-model="newTrek.difficulty">
                <option>Easy</option>
                <option>Moderate</option>
                <option>Hard</option>
              </select>
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">Duration (days)</label>
              <input type="number" class="form-control" v-model="newTrek.duration_days" />
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">Price (INR)</label>
              <input type="number" class="form-control" v-model="newTrek.price" />
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">Total Slots</label>
              <input type="number" class="form-control" v-model="newTrek.total_slots" />
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">Start Date</label>
              <input type="date" class="form-control" v-model="newTrek.start_date" />
            </div>
            <div class="col-md-4">
              <label class="form-label-custom">End Date</label>
              <input type="date" class="form-control" v-model="newTrek.end_date" />
            </div>
            <div class="col-12">
              <label class="form-label-custom">Description</label>
              <textarea class="form-control" v-model="newTrek.description" rows="3"></textarea>
            </div>
          </div>

          <div v-if="errorMessage" class="alert alert-danger mt-3">{{ errorMessage }}</div>

          <div class="mt-4 text-end">
            <button class="btn btn-save-trek" @click="createTrek">Create Trek</button>
          </div>
        </div>
      </div>

      <!-- Treks Directory Table Card -->
      <div class="table-card" id="treks-table-container">
        <div class="table-card-header">
          <h5 class="table-card-title">All Treks</h5>
        </div>
        
        <div class="card-body p-0">
          <div v-if="treks.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-inbox fs-1"></i>
            </div>
            <p class="empty-text">No treks found. Add one above.</p>
          </div>
          
          <div v-else class="table-responsive-container">
            <table class="custom-table" id="treks-table">
              <thead>
                <tr>
                  <th class="col-header px-4">ID</th>
                  <th class="col-header">Name</th>
                  <th class="col-header">Location</th>
                  <th class="col-header">Difficulty</th>
                  <th class="col-header">Slots</th>
                  <th class="col-header">Status</th>
                  <th class="col-header text-end px-4">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="trek in treks" :key="trek.id" class="table-row-item">
                  <td class="cell-primary px-4">#{{ trek.id }}</td>
                  <td class="cell-secondary fw-bold text-dark">{{ trek.name }}</td>
                  <td class="cell-secondary">{{ trek.location }}</td>
                  <td class="cell-secondary">
                    <span class="badge bg-light text-dark px-2.5 py-1">{{ trek.difficulty }}</span>
                  </td>
                  <td class="cell-secondary fw-semibold text-dark">{{ trek.available_slots }}/{{ trek.total_slots }}</td>
                  <td class="cell-secondary">
                    <span class="status-pill"
                      :class="{
                        'status-booked': trek.status === 'open' || trek.status === 'approved',
                        'status-cancelled': trek.status === 'closed' || trek.status === 'pending',
                        'status-completed': trek.status === 'completed',
                      }">
                      {{ trek.status }}
                    </span>
                  </td>
                  <td class="cell-secondary text-end px-4">
                    <button class="btn-action-edit me-2" @click="openEditModal(trek)">
                      Edit
                    </button>
                    <button class="btn-action-delete" @click="deleteTrek(trek.id)">
                      Delete
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Edit Trek Modal -->
      <div v-if="editTrek" class="modal-backdrop-custom" id="edit-trek-modal">
        <div class="modal-dialog-custom">
          <!-- Modal Header -->
          <div class="modal-header-custom">
            <div>
              <span class="modal-pre-title">Edit Route</span>
              <h5 class="modal-main-title">Edit Trek Details</h5>
            </div>

          </div>
          
          <!-- Modal Body -->
          <div class="modal-body-custom">
            <div class="mb-3">
              <label class="form-label-custom">Trek Name</label>
              <input type="text" class="form-control" v-model="editTrek.name" />
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Location</label>
              <input type="text" class="form-control" v-model="editTrek.location" />
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Status</label>
              <select class="form-select" v-model="editTrek.status">
                <option>pending</option>
                <option>approved</option>
                <option>open</option>
                <option>closed</option>
                <option>completed</option>
              </select>
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Price</label>
              <input type="number" class="form-control" v-model="editTrek.price" />
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Assign Trek Staff</label>
              <select class="form-select" v-model="editTrek.assigned_staff_id">
                <option :value="null">-- No Staff Assigned --</option>
                <option v-for="staff in staffList" :key="staff.id" :value="staff.id">
                  {{ staff.name }} ({{ staff.specialization || 'General' }})
                </option>
              </select>
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Total Slots</label>
              <input type="number" class="form-control" v-model="editTrek.total_slots" />
            </div>
            <div class="mb-3">
              <label class="form-label-custom">Start Date</label>
              <input type="date" class="form-control" v-model="editTrek.start_date" />
            </div>
            <div class="mb-3">
              <label class="form-label-custom">End Date</label>
              <input type="date" class="form-control" v-model="editTrek.end_date" />
            </div>            
          </div>
          
          <!-- Modal Footer -->
          <div class="modal-footer-custom gap-2">
            <button class="btn btn-outline-secondary px-4 py-2 rounded-pill fw-semibold" @click="editTrek = null">Cancel</button>
            <button class="btn-save-modal" @click="updateTrek">Save Changes</button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
// Imports
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// Reactive Variables
const treks = ref([])
const showForm = ref(false)
const errorMessage = ref('')
const editTrek = ref(null)
const staffList = ref([])

const newTrek = ref({
  name: '',
  location: '',
  difficulty: 'Moderate',
  duration_days: '',
  price: '',
  total_slots: 20,
  start_date: '',
  end_date: '',
  description: '',
})

// Lifecycle Hooks
onMounted(async () => {
  await fetchTreks()
  await fetchStaff()
})

// API Functions
const fetchStaff = async () => {
  try {
    const response = await api.get('/admin/staff')
    staffList.value = response.data.staff
  } catch (error) {
    console.error('Failed to fetch staff:', error)
  }
}

const fetchTreks = async () => {
  try {
    const response = await api.get('/admin/treks')
    treks.value = response.data.treks
  } catch (error) {
    console.error('Failed to fetch treks:', error)
  }
}

const createTrek = async () => {
  errorMessage.value = ''
  try {
    await api.post('/admin/treks', newTrek.value)
    showForm.value = false
    newTrek.value = {
      name: '', location: '', difficulty: 'Moderate',
      duration_days: '', price: '', total_slots: 20,
      start_date: '', end_date: '', description: '',
    }
    await fetchTreks()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to create trek.'
  }
}

const openEditModal = (trek) => {
  editTrek.value = { ...trek }
}

const updateTrek = async () => {
  try {
    await api.put(`/admin/treks/${editTrek.value.id}`, editTrek.value)
    editTrek.value = null
    await fetchTreks()
  } catch (error) {
    console.error('Failed to update trek:', error)
  }
}

const deleteTrek = async (trekId) => {
  if (!confirm('Are you sure you want to delete this trek?')) return
  try {
    await api.delete(`/admin/treks/${trekId}`)
    await fetchTreks()
  } catch (error) {
    console.error('Failed to delete trek:', error)
  }
}

// Logout
const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>

<style scoped>
/* Main Layout */
.dashboard-layout {
  display: flex;
  min-height: 100vh;
  background-color: #f3f4f6;
}

/* Sidebar */
.sidebar {
  width: 280px;
  min-width: 280px;
  height: 100vh;
  position: sticky;
  top: 0;
  display: flex;
  flex-direction: column;
  z-index: 100;
  background-color: #198754;
  color: #ffffff;
}

.sidebar-header {
  padding: 1.5rem;
  display: flex;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.15);
}

.logo-container {
  background-color: rgba(255, 255, 255, 0.15);
  border-radius: 0.5rem;
  padding: 0.5rem;
  margin-right: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.brand-title {
  font-weight: 700;
  margin: 0;
  color: #ffffff;
  letter-spacing: 0.05em;
}

.portal-badge {
  color: #a7f3d0;
  font-size: 0.75rem;
  text-transform: uppercase;
  font-family: monospace;
}

.sidebar-nav {
  flex-grow: 1;
  padding: 1.5rem 1rem;
}

.sidebar-menu {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  list-style: none;
  margin: 0;
  padding: 0;
}

.sidebar-link {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  text-decoration: none;
  color: rgba(255, 255, 255, 0.85);
  font-weight: 500;
  transition: all 0.2s ease-in-out;
}

.sidebar-link:hover {
  background-color: rgba(255, 255, 255, 0.1);
  color: #ffffff;
}

.sidebar-link.active {
  background-color: #ffffff;
  color: #198754 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}

.sidebar-footer {
  padding: 1rem;
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  margin-top: auto;
}

.logout-button {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  border-radius: 50rem;
  font-weight: 700;
  background-color: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  transition: all 0.2s;
}

.logout-button:hover {
  background-color: #dc3545;
  border-color: #dc3545;
  color: #ffffff;
}

/* Header */
.main-content {
  flex-grow: 1;
  padding: 3rem;
  overflow-y: auto;
}

.page-header {
  margin-bottom: 3rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #dee2e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-title {
  font-weight: 700;
  color: #198754;
  margin: 0;
}

.page-subtitle {
  color: #6c757d;
  margin: 0;
  margin-top: 0.25rem;
  font-size: 0.875rem;
}

.profile-pill {
  background-color: #ffffff;
  border: 1px solid #dee2e6;
  border-radius: 50rem;
  padding: 0.5rem 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.profile-pill:hover {
  transform: translateY(-1px);
}

.profile-avatar {
  background-color: #198754;
  color: #ffffff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  width: 38px;
  height: 38px;
}

.profile-name {
  font-weight: 700;
  color: #212529;
  font-size: 0.95rem;
  line-height: 1.2;
}

.profile-role {
  color: #6c757d;
  font-size: 0.75rem;
}

/* Action Header Block */
.action-header-block {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.btn-add-new-trek {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-add-new-trek:hover {
  background-color: #157347;
  border-color: #146c43;
}

/* Form Card */
.trek-form-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  overflow: hidden;
}

.form-label-custom {
  font-weight: 700;
  color: #495057;
  font-size: 0.75rem;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
  display: block;
}

.btn-save-trek {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 2rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-save-trek:hover {
  background-color: #157347;
}

/* Tables */
.table-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  overflow: hidden;
  margin-bottom: 2rem;
}

.table-card-header {
  background-color: #ffffff;
  border: 0;
  padding: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.table-card-title {
  font-weight: 700;
  color: #212529;
  margin: 0;
}

.table-responsive-container {
  padding-left: 0.5rem;
  padding-right: 0.5rem;
  padding-bottom: 1rem;
}

.custom-table {
  width: 100%;
  margin-bottom: 0;
  border-collapse: collapse;
}

.col-header {
  color: #6c757d;
  font-size: 0.75rem;
  text-transform: uppercase;
  padding: 1rem;
  font-weight: 600;
  border-bottom: 2px solid #f3f4f6;
}

.table-row-item {
  border-bottom: 1px solid #f3f4f6;
  transition: background-color 0.15s ease-in-out;
}

.table-row-item:hover {
  background-color: #f8f9fa;
}

.cell-primary {
  padding: 1rem;
  font-weight: 700;
  color: #212529;
}

.cell-secondary {
  padding: 1rem;
  color: #495057;
}

/* Badges & Pills */
.status-pill {
  padding: 0.4rem 0.8rem;
  font-weight: 600;
  font-size: 0.75rem;
  border-radius: 30rem;
}

.status-booked {
  background-color: #e8f5e9;
  color: #198754;
}

.status-cancelled {
  background-color: #ffe4e6;
  color: #dc3545;
}

.status-completed {
  background-color: #f3f4f6;
  color: #1f2937;
}

/* Actions buttons */
.btn-action-edit {
  background-color: #fef3c7;
  color: #97570f;
  border: 1px solid transparent;
  padding: 0.375rem 1rem;
  font-weight: 700;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.btn-action-edit:hover {
  background-color: #d97706;
  color: #ffffff;
}

.btn-action-delete {
  background-color: #ffe4e6;
  color: #dc3545;
  border: 1px solid transparent;
  padding: 0.375rem 1rem;
  font-weight: 700;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.btn-action-delete:hover {
  background-color: #dc3545;
  color: #ffffff;
}

/* Empty States */
.empty-state {
  padding: 3rem;
  text-align: center;
}

.empty-icon {
  color: #6c757d;
  margin-bottom: 1rem;
}

.empty-text {
  color: #6c757d;
  margin: 0;
}

/* Modals */
.modal-backdrop-custom {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(0, 0, 0, 0.4);
  backdrop-filter: blur(4px);
  z-index: 1050;
  padding: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-dialog-custom {
  width: 100%;
  max-width: 600px;
  background-color: #ffffff;
  border-radius: 1rem;
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  border: 1px solid #dee2e6;
  animation: modal-fade-in 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.modal-header-custom {
  padding: 1.5rem;
  border-bottom: 1px solid #dee2e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #f8f9fa;
}

.modal-pre-title {
  background-color: #e8f5e9;
  color: #198754;
  margin-bottom: 0.25rem;
  padding: 0.25rem 0.5rem;
  border-radius: 50rem;
  text-transform: uppercase;
  font-size: 0.75rem;
  font-family: monospace;
  font-weight: 600;
  display: inline-block;
}

.modal-main-title {
  font-weight: 700;
  color: #212529;
  margin: 0;
}

.modal-close-btn {
  border: 0;
  background: transparent;
  color: #6c757d;
  font-size: 1.5rem;
  transition: all 0.2s;
}

.modal-close-btn:hover {
  transform: rotate(90deg);
  color: #dc3545;
}

.modal-body-custom {
  padding: 1.5rem;
  overflow-y: auto;
  max-height: 70vh;
}

.modal-footer-custom {
  padding: 1rem 1.5rem;
  background-color: #f8f9fa;
  border-top: 1px solid #dee2e6;
  display: flex;
  justify-content: end;
}

.btn-save-modal {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-save-modal:hover {
  background-color: #157347;
}

@keyframes modal-fade-in {
  from {
    opacity: 0;
    transform: translateY(20px) scale(0.98);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

/* Scrollbars */
::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}
</style>
