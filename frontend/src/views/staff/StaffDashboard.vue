<template>
  <div class="dashboard-layout" id="staff-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="staff-sidebar">
      <!-- Sidebar Header -->
      <div class="sidebar-header">
        <div class="logo-container">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="brand-title">TrekMate</h5>
          <span class="portal-badge">Staff Portal</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav">
        <ul class="sidebar-menu">
          <li class="menu-item">
            <router-link to="/staff/dashboard" class="sidebar-link active">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/treks" class="sidebar-link">
              <i class="bi bi-map-fill"></i>
              <span>My Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/participants" class="sidebar-link">
              <i class="bi bi-people-fill"></i>
              <span>Participants</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/profile" class="sidebar-link">
              <i class="bi bi-person-fill"></i>
              <span>Profile</span>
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
    <main class="main-content" id="staff-main-content">
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <h1 class="page-title">My Dashboard</h1>
          <p class="page-subtitle">Manage your assigned treks, update slots, and view participants.</p>
        </div>
        <div class="profile-pill">
          <div class="profile-avatar">
            {{ staffName ? staffName.charAt(0).toUpperCase() : 'S' }}
          </div>
          <div class="profile-info">
            <div class="profile-name">{{ staffName }}</div>
            <div class="profile-role">Staff Portal</div>
          </div>
        </div>
      </header>

      <!-- Statistics Row -->
      <div class="stats-row" id="stats-section">
        <!-- Assigned Treks Stat -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Assigned Treks</span>
                <h2 class="stats-value" id="stat-assigned-treks">
                  {{ dashboardData.assigned_treks_count }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-success">
                <i class="bi bi-compass fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Total Participants Stat -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Participants</span>
                <h2 class="stats-value" id="stat-total-participants">
                  {{ dashboardData.total_participants }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-info">
                <i class="bi bi-people fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Ongoing Treks Stat -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Ongoing Treks</span>
                <h2 class="stats-value" id="stat-ongoing-treks">
                  {{ dashboardData.ongoing_treks_count }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-warning">
                <i class="bi bi-calendar-event fs-4"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Assigned Treks Table Card -->
      <div class="table-card" id="assigned-treks-container">
        <div class="table-card-header">
          <h5 class="table-card-title">My Assigned Treks</h5>
          <span class="status-badge status-active">
            Active Assignments
          </span>
        </div>
        
        <div class="card-body p-0">
          <div v-if="!dashboardData.assigned_treks || dashboardData.assigned_treks.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-inbox fs-1"></i>
            </div>
            <p class="empty-text">No treks assigned yet.</p>
          </div>
          
          <div v-else class="table-responsive-container">
            <table class="custom-table" id="assigned-treks-table">
              <thead>
                <tr>
                  <th class="col-header">Name</th>
                  <th class="col-header">Location</th>
                  <th class="col-header">Dates</th>
                  <th class="col-header">Slots</th>
                  <th class="col-header">Status</th>
                  <th class="col-header text-end">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="trek in dashboardData.assigned_treks" :key="trek.id" class="table-row-item">
                  <td class="cell-primary">
                    {{ trek.name }}
                  </td>
                  <td class="cell-secondary">
                    {{ trek.location }}
                  </td>
                  <td class="cell-secondary">
                    {{ trek.start_date || '-' }} to {{ trek.end_date || '-' }}
                  </td>
                  <td class="cell-secondary">
                    <div class="slots-info">
                      <span class="slots-available">{{ trek.available_slots }}</span>
                      <span class="slots-separator">/</span>
                      <span class="slots-total">{{ trek.total_slots }}</span>
                    </div>
                  </td>
                  <td class="cell-secondary">
                    <span class="status-pill" :class="'status-' + trek.status">
                      {{ trek.status }}
                    </span>
                  </td>
                  <td class="cell-secondary text-end">
                    <button class="action-button-success" @click="openManageTrek(trek)" id="btn-manage-trek">
                      Manage
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Manage Trek Modal -->
      <div v-if="selectedTrek" class="modal-backdrop-custom" id="manage-trek-modal">
        <div class="modal-dialog-custom">
          <!-- Modal Header -->
          <div class="modal-header-custom">
            <div>
              <span class="modal-pre-title">Trek Control</span>
              <h5 class="modal-main-title">Manage Trek: {{ selectedTrek.name }}</h5>
            </div>
            <button class="modal-close-btn" @click="selectedTrek = null" id="btn-close-modal">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>
          
          <!-- Modal Body -->
          <div class="modal-body-custom">
            <!-- Trek Dates Display -->
            <div class="mb-4 p-3 bg-light rounded-3 border d-flex align-items-center gap-3">
              <div class="bg-success-light text-success p-2 rounded-circle" style="background-color: rgba(25, 135, 84, 0.1);">
                <i class="bi bi-calendar3 fs-5"></i>
              </div>
              <div>
                <div class="text-muted small fw-semibold">Trek Schedule</div>
                <div class="text-dark fw-bold">{{ selectedTrek.start_date || '-' }} to {{ selectedTrek.end_date || '-' }}</div>
              </div>
            </div>

            <!-- Update Status and Slots -->
            <div class="row g-4 mb-4">
              <div class="col-md-6">
                <label class="form-label-custom">Trek Status</label>
                <div class="input-group">
                  <span class="input-group-text bg-white text-muted">
                    <i class="bi bi-activity text-success"></i>
                  </span>
                  <select class="form-select" v-model="selectedTrek.status" id="select-status">
                    <option>approved</option>
                    <option>open</option>
                    <option>closed</option>
                    <option>completed</option>
                  </select>
                </div>
              </div>
              <div class="col-md-6">
                <label class="form-label-custom">Available Slots</label>
                <div class="input-group">
                  <span class="input-group-text bg-white text-muted">
                    <i class="bi bi-person-workspace text-success"></i>
                  </span>
                  <input type="number" class="form-control" v-model="selectedTrek.available_slots" id="input-slots" />
                </div>
              </div>
            </div>

            <div class="d-flex justify-content-end mb-4">
              <button class="btn-save-changes" @click="updateTrek" id="btn-save-trek">
                <i class="bi bi-check-circle-fill me-1"></i> Save Changes
              </button>
            </div>

            <!-- Participants List -->
            <div class="participants-section">
              <div class="participants-header">
                <h6 class="participants-title">
                  <i class="bi bi-people-fill text-success me-2"></i> Registered Participants
                </h6>
                <span class="participants-count-badge">
                  {{ participants.length }} booked
                </span>
              </div>
              
              <div v-if="participants.length === 0" class="empty-participants-state">
                <p class="empty-participants-text">No participants yet for this trek.</p>
              </div>
              
              <div v-else class="table-responsive rounded-3 border">
                <table class="table table-hover align-middle mb-0" id="participants-table">
                  <thead class="bg-light">
                    <tr>
                      <th class="px-3 py-2 small text-uppercase">Name</th>
                      <th class="py-2 small text-uppercase">Email</th>
                      <th class="py-2 small text-uppercase text-center">People</th>
                      <th class="py-2 small text-uppercase">Booking Date</th>
                      <th class="py-2 small text-uppercase text-end px-3">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="booking in participants" :key="booking.id">
                      <td class="px-3 py-2 fw-semibold text-dark">{{ booking.user_name }}</td>
                      <td class="py-2 text-secondary">{{ booking.user_email }}</td>
                      <td class="py-2 text-center fw-bold text-dark">
                        <span class="badge bg-light text-dark border rounded px-2">{{ booking.num_people }}</span>
                      </td>
                      <td class="py-2 text-secondary">{{ new Date(booking.booking_date).toLocaleDateString() }}</td>
                      <td class="py-2 text-end px-3">
                        <span class="badge bg-success-light text-success rounded-pill px-2 py-1 small">
                          {{ booking.booking_status }}
                        </span>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
          
          <!-- Modal Footer -->
          <div class="modal-footer-custom">
            <button class="btn btn-outline-secondary px-4 py-2 rounded-pill fw-semibold" @click="selectedTrek = null" id="btn-close-modal-footer">Close</button>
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
const staffName = ref('')
const dashboardData = ref({
  assigned_treks_count: 0,
  total_participants: 0,
  ongoing_treks_count: 0,
  assigned_treks: [],
})
const selectedTrek = ref(null)
const participants = ref([])

// Lifecycle Hooks
onMounted(async () => {
  try {
    const response = await api.get('/staff/dashboard')
    dashboardData.value = response.data
    staffName.value = response.data.staff_name
  } catch (error) {
    console.error('Failed to load staff dashboard:', error)
  }
})

// API Functions
const openManageTrek = async (trek) => {
  selectedTrek.value = { ...trek }
  try {
    const response = await api.get(`/staff/treks/${trek.id}`)
    participants.value = response.data.participants
  } catch (error) {
    console.error('Failed to fetch participants:', error)
  }
}

const updateTrek = async () => {
  try {
    await api.put(`/staff/treks/${selectedTrek.value.id}`, {
      status: selectedTrek.value.status,
      available_slots: selectedTrek.value.available_slots,
    })
    const response = await api.get('/staff/dashboard')
    dashboardData.value = response.data
    selectedTrek.value = null
  } catch (error) {
    console.error('Failed to update trek:', error)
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

/* Stats Cards */
.stats-row {
  display: flex;
  flex-wrap: wrap;
  margin-right: -12px;
  margin-left: -12px;
  margin-bottom: 3rem;
}

.stats-column {
  flex: 0 0 auto;
  width: 33.333333%;
  padding-right: 12px;
  padding-left: 12px;
}

.stats-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  padding: 1rem;
  height: 100%;
}

.stats-card-body {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.5rem;
}

.stats-label {
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #6c757d;
  font-weight: 700;
  font-size: 0.75rem;
}

.stats-value {
  font-weight: 800;
  color: #212529;
  margin-top: 0.5rem;
  margin-bottom: 0;
}

.stats-icon-wrapper {
  flex-shrink: 0;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
}

.stats-icon-success {
  background-color: #e8f5e9;
  color: #198754;
}

.stats-icon-info {
  background-color: #e0f2fe;
  color: #0284c7;
}

.stats-icon-warning {
  background-color: #fef3c7;
  color: #d97706;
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

/* Badges */
.status-badge {
  padding: 0.5rem 1rem;
  font-weight: 600;
  font-size: 0.75rem;
  border-radius: 50rem;
}

.status-active {
  background-color: #e8f5e9;
  color: #198754;
}

.status-pill {
  padding: 0.4rem 0.8rem;
  font-weight: 600;
  font-size: 0.75rem;
  border-radius: 50rem;
}

.status-approved {
  background-color: #e0f2fe;
  color: #0369a1;
}

.status-open {
  background-color: #e8f5e9;
  color: #198754;
}

.status-closed {
  background-color: #f3f4f6;
  color: #4b5563;
}

.status-completed {
  background-color: #f3f4f6;
  color: #1f2937;
}

/* Buttons */
.action-button-success {
  background-color: #2fa338;
  color: #251b9b;
  border: 1px solid transparent;
  padding: 0.375rem 1rem;
  border-radius: 50rem;
  font-weight: 600;
  font-size: 0.875rem;
  transition: all 0.2s ease-in-out;
}

.action-button-success:hover {
  background-color: #198754;
  color: #ffffff;
}

.btn-save-changes {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-save-changes:hover {
  background-color: #157347;
  border-color: #146c43;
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

/* Slots Info */
.slots-info {
  display: flex;
  align-items: center;
  gap: 0.25rem;
}

.slots-available {
  font-weight: 600;
  color: #212529;
}

.slots-separator {
  color: #6c757d;
}

.slots-total {
  color: #6c757d;
  font-size: 0.875rem;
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
  max-width: 800px;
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

.form-label-custom {
  font-weight: 700;
  color: #495057;
  font-size: 0.75rem;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
  display: block;
}

.participants-section {
  border-top: 1px solid #dee2e6;
  padding-top: 1.5rem;
}

.participants-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.participants-title {
  font-weight: 700;
  color: #212529;
  margin: 0;
}

.participants-count-badge {
  background-color: #f8f9fa;
  color: #212529;
  border: 1px solid #dee2e6;
  border-radius: 50rem;
  padding: 0.25rem 0.75rem;
  font-size: 0.875rem;
  font-weight: 600;
}

.empty-participants-state {
  text-align: center;
  padding: 2rem;
  background-color: #f8f9fa;
  border-radius: 0.5rem;
  border: 1px dashed #dee2e6;
}

.empty-participants-text {
  color: #6c757d;
  margin: 0;
  font-size: 0.875rem;
}

.modal-footer-custom {
  padding: 1rem 1.5rem;
  background-color: #f8f9fa;
  border-top: 1px solid #dee2e6;
  display: flex;
  justify-content: end;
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
