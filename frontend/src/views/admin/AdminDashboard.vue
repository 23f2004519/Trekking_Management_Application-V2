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
            <router-link to="/admin/dashboard" class="sidebar-link active">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/treks" class="sidebar-link">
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
          <h1 class="page-title">Dashboard</h1>
          <p class="page-subtitle">Manage treks, staff, trekkers and bookings from one place.</p>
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

      <!-- Statistics Row -->
      <div class="stats-row" id="stats-section">
        <!-- Total Treks Card -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Treks</span>
                <h2 class="stats-value" id="stat-total-treks">{{ stats.total_treks }}</h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-success">
                <i class="bi bi-compass fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Total Trekkers Card -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Trekkers</span>
                <h2 class="stats-value" id="stat-total-trekkers">{{ stats.total_users }}</h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-info">
                <i class="bi bi-people fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Total Staff Card -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Staff</span>
                <h2 class="stats-value" id="stat-total-staff">{{ stats.total_staff }}</h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-warning">
                <i class="bi bi-person-badge fs-4"></i>
              </div>
            </div>
          </div>
        </div>

        <!-- Total Bookings Card -->
        <div class="stats-column">
          <div class="stats-card">
            <div class="stats-card-body">
              <div>
                <span class="stats-label">Total Bookings</span>
                <h2 class="stats-value" id="stat-total-bookings">{{ stats.total_bookings }}</h2>
              </div>
              <div class="stats-icon-wrapper stats-icon-danger">
                <i class="bi bi-calendar-check fs-4"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Quick Actions Grid -->
      <div class="quick-actions-card" id="quick-actions-card">
        <h5 class="quick-actions-title">Quick Actions</h5>
        <div class="quick-actions-grid">
          <!-- Add Trek Action -->
          <div class="grid-item">
            <router-link to="/admin/treks" class="quick-action-item">
              <div class="quick-action-icon bg-success">
                <i class="bi bi-plus-lg fs-5"></i>
              </div>
              <span class="quick-action-label">Add Trek</span>
            </router-link>
          </div>
          
          <!-- Add Staff Action -->
          <div class="grid-item">
            <router-link to="/admin/staff" class="quick-action-item">
              <div class="quick-action-icon bg-success">
                <i class="bi bi-person-plus-fill fs-5"></i>
              </div>
              <span class="quick-action-label">Add Staff</span>
            </router-link>
          </div>

          <!-- View Trekkers Action -->
          <div class="grid-item">
            <router-link to="/admin/users" class="quick-action-item">
              <div class="quick-action-icon bg-success">
                <i class="bi bi-people-fill fs-5"></i>
              </div>
              <span class="quick-action-label">View Trekkers</span>
            </router-link>
          </div>

          <!-- View Bookings Action -->
          <div class="grid-item">
            <router-link to="/admin/bookings" class="quick-action-item">
              <div class="quick-action-icon bg-success">
                <i class="bi bi-calendar-event-fill fs-5"></i>
              </div>
              <span class="quick-action-label">View Bookings</span>
            </router-link>
          </div>
        </div>
      </div>

      <!-- Recent Bookings Table Card -->
      <div class="table-card" id="recent-bookings-container">
        <div class="table-card-header">
          <h5 class="table-card-title">Recent Bookings</h5>
          <router-link to="/admin/bookings" class="view-all-link">
            View All <i class="bi bi-arrow-right ms-1"></i>
          </router-link>
        </div>
        
        <div class="card-body p-0">
          <div v-if="stats.recent_bookings && stats.recent_bookings.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-inbox fs-1"></i>
            </div>
            <p class="empty-text">No bookings yet.</p>
          </div>
          
          <div v-else class="table-responsive-container">
            <table class="custom-table" id="recent-bookings-table">
              <thead>
                <tr>
                  <th class="col-header px-4">ID</th>
                  <th class="col-header">User</th>
                  <th class="col-header">Trek</th>
                  <th class="col-header">Date</th>
                  <th class="col-header text-end px-4">Status</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="booking in stats.recent_bookings" :key="booking.id" class="table-row-item">
                  <td class="cell-primary px-4">#{{ booking.id }}</td>
                  <td class="cell-secondary fw-bold text-dark">
                    {{ booking.user_name }}
                  </td>
                  <td class="cell-secondary">
                    {{ booking.trek_name }}
                  </td>
                  <td class="cell-secondary">
                    <i class="bi bi-calendar3 text-muted me-1 small"></i>{{ new Date(booking.booking_date).toLocaleDateString() }}
                  </td>
                  <td class="cell-secondary text-end px-4">
                    <span class="status-pill"
                      :class="{
                        'status-booked': booking.booking_status === 'booked',
                        'status-cancelled': booking.booking_status === 'cancelled',
                        'status-completed': booking.booking_status === 'completed',
                      }">
                      {{ booking.booking_status === 'booked' ? 'Booked' : booking.booking_status }}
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
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// Reactive Variables
const stats = ref({
  total_treks: 0,
  total_users: 0,
  total_staff: 0,
  total_bookings: 0,
  recent_bookings: [],
})

// Lifecycle Hooks
onMounted(async () => {
  try {
    const response = await api.get('/admin/dashboard')
    stats.value = response.data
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
  width: 25%;
  padding-right: 12px;
  padding-left: 12px;
}

@media (max-width: 992px) {
  .stats-column {
    width: 50%;
    margin-bottom: 1rem;
  }
}

@media (max-width: 576px) {
  .stats-column {
    width: 100%;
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
  color: #13c06f;
}

.stats-icon-info {
  background-color: #e0f2fe;
  color: #0284c7;
}

.stats-icon-warning {
  background-color: #fef3c7;
  color: #d97706;
}

.stats-icon-danger {
  background-color: #ffe4e6;
  color: #dc3545;
}

/* Quick Actions Card */
.quick-actions-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  padding: 1.5rem;
  margin-bottom: 3rem;
}

.quick-actions-title {
  font-weight: 700;
  color: #212529;
  margin-bottom: 1.5rem;
}

.quick-actions-grid {
  display: flex;
  flex-wrap: wrap;
  margin-right: -12px;
  margin-left: -12px;
}

.grid-item {
  flex: 0 0 auto;
  width: 25%;
  padding-right: 12px;
  padding-left: 12px;
}

@media (max-width: 768px) {
  .grid-item {
    width: 50%;
    margin-bottom: 1rem;
  }
}

.quick-action-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
  border-radius: 1rem;
  background-color: #f8f9fa;
  border: 1px solid #e9ecef;
  text-decoration: none;
  transition: all 0.2s ease-in-out;
}

.quick-action-item:hover {
  transform: translateY(-3px);
  background-color: #ffffff;
  border-color: #198754;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
}

.quick-action-icon {
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1rem;
  width: 48px;
  height: 48px;
  transition: all 0.2s ease-in-out;
}

.quick-action-item:hover .quick-action-icon {
  transform: scale(1.1);
}

.quick-action-label {
  font-weight: 600;
  color: #212529;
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

/* Badges */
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

.bg-success {
    --bs-bg-opacity: 1;
    background-color: #a7f3d0 !important;
}
</style>
