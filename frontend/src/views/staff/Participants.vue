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
            <router-link to="/staff/dashboard" class="sidebar-link">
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
            <router-link to="/staff/participants" class="sidebar-link active">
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
          <h1 class="page-title">Trek Participants</h1>
          <p class="page-subtitle">Track, filter, and review bookings for all the expeditions assigned to you.</p>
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

      <!-- Filters & Select Card -->
      <div class="filter-card mb-4">
        <div class="card-body p-4">
          <div class="row align-items-center">
            <div class="col-md-6">
              <label class="form-label-custom">Select Assigned Trek to Filter</label>
              <select class="form-select" v-model="selectedTrekId" @change="loadParticipantsForSelectedTrek">
                <option :value="null">-- View All Assigned Participants --</option>
                <option v-for="trek in assignedTreks" :key="trek.id" :value="trek.id">
                  {{ trek.name }} ({{ trek.location }})
                </option>
              </select>
            </div>
            <div class="col-md-6 text-md-end mt-3 mt-md-0">
              <div class="participants-summary-box">
                <span class="summary-label">Total Assigned Participants:</span>
                <span class="summary-value">{{ totalParticipantsCount }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Participants Directory Table Card -->
      <div class="table-card">
        <div class="table-card-header">
          <h5 class="table-card-title">Participants Directory</h5>
          <span class="status-badge status-active">
            {{ selectedTrekId ? 'Filtered' : 'All Bookings' }}
          </span>
        </div>

        <div class="card-body p-0">
          <div v-if="loading" class="empty-state">
            <div class="spinner-border text-success" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <p class="empty-text mt-2">Fetching bookings data...</p>
          </div>

          <div v-else-if="filteredParticipants.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-people fs-1"></i>
            </div>
            <p class="empty-text">No registered participants found for the selected view.</p>
          </div>

          <div v-else class="table-responsive-container">
            <table class="custom-table" id="participants-directory-table">
              <thead>
                <tr>
                  <th class="col-header">Participant Name</th>
                  <th class="col-header">Email Address</th>
                  <th class="col-header">Trek assigned</th>
                  <th class="col-header text-center">Group Size</th>
                  <th class="col-header">Booking Date</th>
                  <th class="col-header text-end">Booking Status</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="booking in filteredParticipants" :key="booking.id" class="table-row-item">
                  <td class="cell-primary">
                    {{ booking.user_name }}
                  </td>
                  <td class="cell-secondary">
                    {{ booking.user_email }}
                  </td>
                  <td class="cell-secondary fw-semibold">
                    {{ booking.trek_name }}
                  </td>
                  <td class="cell-secondary text-center">
                    <span class="badge bg-light text-dark border rounded px-2.5 py-1">
                      {{ booking.num_people }}
                    </span>
                  </td>
                  <td class="cell-secondary">
                    {{ new Date(booking.booking_date).toLocaleDateString() }}
                  </td>
                  <td class="cell-secondary text-end">
                    <span class="status-pill status-booked">
                      {{ booking.booking_status }}
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
// Imports
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// Reactive Variables
const staffName = ref('')
const assignedTreks = ref([])
const selectedTrekId = ref(null)
const allParticipantsList = ref([])
const filteredParticipants = ref([])
const totalParticipantsCount = ref(0)
const loading = ref(false)

// Lifecycle Hooks
onMounted(async () => {
  await fetchInitialData()
})

// API Functions
const fetchInitialData = async () => {
  loading.value = true
  try {
    const response = await api.get('/staff/dashboard')
    assignedTreks.value = response.data.assigned_treks || []
    staffName.value = response.data.staff_name || 'Staff'
    totalParticipantsCount.value = response.data.total_participants || 0

    // Gather participants for all assigned treks
    const tempParticipants = []
    for (const trek of assignedTreks.value) {
      const pRes = await api.get(`/staff/treks/${trek.id}`)
      if (pRes.data && pRes.data.participants) {
        // Map to include trek_name
        pRes.data.participants.forEach(p => {
          tempParticipants.push({
            ...p,
            trek_name: trek.name,
            trek_id: trek.id
          })
        })
      }
    }
    allParticipantsList.value = tempParticipants
    filteredParticipants.value = [...allParticipantsList.value]
  } catch (error) {
    console.error('Failed to fetch participants data:', error)
  } finally {
    loading.value = false
  }
}

// Event Handlers
const loadParticipantsForSelectedTrek = () => {
  if (selectedTrekId.value === null) {
    filteredParticipants.value = [...allParticipantsList.value]
  } else {
    filteredParticipants.value = allParticipantsList.value.filter(
      p => p.trek_id === selectedTrekId.value
    )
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

/* Filter Card */
.filter-card {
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

.participants-summary-box {
  background-color: #f8f9fa;
  border: 1px solid #dee2e6;
  padding: 0.75rem 1.5rem;
  border-radius: 50rem;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.summary-label {
  color: #495057;
  font-weight: 600;
  font-size: 0.875rem;
}

.summary-value {
  color: #198754;
  font-weight: 700;
  font-size: 1.1rem;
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

.status-booked {
  background-color: #e8f5e9;
  color: #198754;
}

/* Empty State */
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
