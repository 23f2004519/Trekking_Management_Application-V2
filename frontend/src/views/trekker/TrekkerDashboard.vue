<template>
  <div class="dashboard-layout" id="trekker-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="trekker-sidebar">
      <!-- Sidebar Header -->
      <div class="sidebar-header">
        <div class="logo-container">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="brand-title">TrekMate</h5>
          <span class="portal-badge">Trekker Portal</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav">
        <ul class="sidebar-menu">
          <li class="menu-item">
            <router-link to="/trekker/dashboard" class="sidebar-link active">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/browse" class="sidebar-link">
              <i class="bi bi-search"></i>
              <span>Browse Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/bookings" class="sidebar-link">
              <i class="bi bi-calendar-check-fill"></i>
              <span>My Bookings</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/profile" class="sidebar-link">
              <i class="bi bi-person-fill"></i>
              <span>My Profile</span>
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
    <main class="main-content" id="trekker-main-content">
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <h1 class="page-title">My Dashboard</h1>
          <p class="page-subtitle">Welcome back! View your stats, upcoming treks, and booking history.</p>
        </div>
        <div class="profile-pill">
          <div class="profile-avatar">
            {{ userName ? userName.charAt(0).toUpperCase() : 'T' }}
          </div>
          <div class="profile-info">
            <div class="profile-name">{{ userName }}</div>
            <div class="profile-role">Trekker Portal</div>
          </div>
        </div>
      </header>

      <!-- Statistics Row -->
      <div class="stats-row" id="stats-section">
        <!-- Total Bookings -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Bookings</span>
                <h2 class="stats-value" id="stat-total-bookings">
                  {{ totalBookings }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-info">
                <i class="bi bi-calendar-check fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Active Bookings -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Active Bookings</span>
                <h2 class="stats-value" id="stat-active-bookings">
                  {{ activeBookings }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-success">
                <i class="bi bi-check-circle fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Completed Treks -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Completed Treks</span>
                <h2 class="stats-value" id="stat-completed-treks">
                  {{ completedBookings }}
                </h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-warning">
                <i class="bi bi-award fs-4"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Recent Bookings Table Card -->
      <div class="table-card" id="recent-bookings-container">
        <div class="table-card-header">
          <h5 class="table-card-title">My Recent Bookings</h5>
          <router-link to="/trekker/bookings" class="view-all-link">
            View All <i class="bi bi-arrow-right ms-1"></i>
          </router-link>
        </div>
        
        <div class="card-body p-0">
          <div v-if="bookings.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-inbox fs-1"></i>
            </div>
            <p class="empty-text mb-3">No bookings yet.</p>
            <router-link to="/trekker/browse" class="btn btn-browse-action">
              Browse Treks
            </router-link>
          </div>
          
          <div v-else class="table-responsive-container">
            <table class="custom-table" id="recent-bookings-table">
              <thead>
                <tr>
                  <th class="col-header px-4">Trek Name</th>
                  <th class="col-header">Location</th>
                  <th class="col-header">Group size</th>
                  <th class="col-header">Total Amount</th>
                  <th class="col-header text-end px-4">Status</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="booking in bookings.slice(0, 5)" :key="booking.id" class="table-row-item">
                  <td class="cell-primary px-4">
                    {{ booking.trek_name }}
                  </td>
                  <td class="cell-secondary">
                    <i class="bi bi-geo-alt-fill text-muted me-1 small"></i>{{ booking.trek_location }}
                  </td>
                  <td class="cell-secondary">
                    <span class="badge bg-light text-dark border rounded px-2.5 py-1">{{ booking.num_people }}</span>
                  </td>
                  <td class="cell-secondary fw-bold text-dark">Rs. {{ booking.total_amount }}</td>
                  <td class="cell-secondary text-end px-4">
                    <span class="status-pill"
                      :class="{
                        'status-booked': booking.booking_status === 'booked',
                        'status-cancelled': booking.booking_status === 'cancelled',
                        'status-completed': booking.booking_status === 'completed',
                      }">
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
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// State Variables
const bookings = ref([])
const userName = ref(JSON.parse(localStorage.getItem('user') || '{}').name || 'Trekker')

// Computed Properties
const totalBookings = computed(() => bookings.value.length)

const activeBookings = computed(() =>
  bookings.value.filter((b) => b.booking_status === 'booked').length
)

const completedBookings = computed(() =>
  bookings.value.filter((b) => b.booking_status === 'completed').length
)

// Lifecycle Hooks
onMounted(async () => {
  try {
    const response = await api.get('/trekker/bookings')
    bookings.value = response.data.bookings
  } catch (error) {
    console.error('Failed to load dashboard:', error)
  }
})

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

@media (max-width: 768px) {
  .stats-column {
    width: 100%;
    margin-bottom: 1rem;
  }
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

.view-all-link {
  color: #198754;
  font-weight: 700;
  text-decoration: none;
  font-size: 0.875rem;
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
  border-radius: 50rem;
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

.btn-browse-action {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-browse-action:hover {
  background-color: #157347;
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
