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
            <router-link to="/admin/treks" class="sidebar-link">
              <i class="bi bi-map-fill"></i>
              <span>Manage Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/admin/staff" class="sidebar-link active">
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
          <h1 class="page-title">Trek Staff</h1>
          <p class="page-subtitle">Manage trekking guides, instructors, and assign active roles.</p>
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

      <!-- Action Header Block -->
      <div class="action-header-block mb-4">
        <h4 class="fw-bold text-dark m-0">Trek Staff Directory</h4>
        <button class="btn btn-add-new-staff" @click="showForm = !showForm">
          {{ showForm ? 'Cancel' : '+ Create New Staff' }}
        </button>
      </div>

      <!-- Create Staff Form Card -->
      <div v-if="showForm" class="staff-form-card mb-4">
        <div class="card-header bg-white border-0 pt-4 px-4 pb-0">
          <h5 class="fw-bold text-dark m-0">Create New Staff Profile</h5>
        </div>
        <div class="card-body p-4">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="form-label-custom">Full Name</label>
              <input type="text" class="form-control" v-model="newStaff.name" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Email Address</label>
              <input type="email" class="form-control" v-model="newStaff.email" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Secure Password</label>
              <input type="password" class="form-control" v-model="newStaff.password" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Contact Number</label>
              <input type="text" class="form-control" v-model="newStaff.phone" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Years of Experience</label>
              <input type="text" class="form-control" v-model="newStaff.experience" placeholder="e.g. 5 years" />
            </div>
            <div class="col-md-6">
              <label class="form-label-custom">Specialization Area</label>
              <input type="text" class="form-control" v-model="newStaff.specialization" placeholder="e.g. High Altitude" />
            </div>
          </div>

          <!-- Message Alerts -->
          <div v-if="errorMessage" class="alert alert-danger mt-3">{{ errorMessage }}</div>
          <div v-if="successMessage" class="alert alert-success mt-3">{{ successMessage }}</div>

          <div class="mt-4 text-end">
            <button class="btn btn-save-staff" @click="createStaff">Create Staff</button>
          </div>
        </div>
      </div>

      <!-- Staff Members Directory Table -->
      <div class="table-card" id="staff-table-container">
        <div class="table-card-header">
          <h5 class="table-card-title">All Staff Members</h5>
        </div>
        
        <div class="card-body p-0">
          <div v-if="staffList.length === 0" class="empty-state">
            <div class="empty-icon">
              <i class="bi bi-inbox fs-1"></i>
            </div>
            <p class="empty-text">No staff members registered yet.</p>
          </div>
          
          <div v-else class="table-responsive-container">
            <table class="custom-table" id="staff-table">
              <thead>
                <tr>
                  <th class="col-header px-4">ID</th>
                  <th class="col-header">Name</th>
                  <th class="col-header">Email Address</th>
                  <th class="col-header">Phone</th>
                  <th class="col-header">Experience</th>
                  <th class="col-header">Specialization</th>
                  <th class="col-header">Status</th>
                  <th class="col-header text-end px-4">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="staff in staffList" :key="staff.id" class="table-row-item">
                  <td class="cell-primary px-4">#{{ staff.id }}</td>
                  <td class="cell-secondary fw-bold text-dark">{{ staff.name }}</td>
                  <td class="cell-secondary">{{ staff.email }}</td>
                  <td class="cell-secondary">{{ staff.phone || '-' }}</td>
                  <td class="cell-secondary fw-semibold text-dark">{{ staff.experience || '-' }}</td>
                  <td class="cell-secondary">{{ staff.specialization || '-' }}</td>
                  <td class="cell-secondary">
                    <span class="status-pill" :class="staff.status === 'active' ? 'status-active-badge' : 'status-blacklist-badge'">
                      {{ staff.status }}
                    </span>
                  </td>
                  <td class="cell-secondary text-end px-4">
                    <button
                      class="btn btn-toggle-status"
                      :class="staff.status === 'active' ? 'btn-blacklist' : 'btn-activate'"
                      @click="toggleStaffStatus(staff.user_id)">
                      {{ staff.status === 'active' ? 'Blacklist' : 'Activate' }}
                    </button>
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
const staffList = ref([])
const showForm = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const newStaff = ref({
  name: '',
  email: '',
  password: '',
  phone: '',
  experience: '',
  specialization: '',
})

// Lifecycle Hooks
onMounted(async () => {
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

const createStaff = async () => {
  errorMessage.value = ''
  successMessage.value = ''
  try {
    await api.post('/admin/staff', newStaff.value)
    successMessage.value = 'Staff created successfully!'
    newStaff.value = { name: '', email: '', password: '', phone: '', experience: '', specialization: '' }
    showForm.value = false
    await fetchStaff()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to create staff.'
  }
}

const toggleStaffStatus = async (userId) => {
  try {
    await api.put(`/admin/users/${userId}/toggle-active`)
    await fetchStaff()
  } catch (error) {
    console.error('Failed to toggle status:', error)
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

.btn-add-new-staff {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-add-new-staff:hover {
  background-color: #157347;
  border-color: #146c43;
}

/* Form Card */
.staff-form-card {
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

.btn-save-staff {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 2rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-save-staff:hover {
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
  border-radius: 50rem;
}

.status-active-badge {
  background-color: #e8f5e9;
  color: #198754;
}

.status-blacklist-badge {
  background-color: #ffe4e6;
  color: #dc3545;
}

/* Toggle Status Buttons */
.btn-toggle-status {
  padding: 0.375rem 1.25rem;
  font-weight: 600;
  font-size: 0.875rem;
  transition: all 0.2s ease-in-out;
}

.btn-blacklist {
  background-color: #e9b3de;
  color: #dc3545;
  border: 1px solid transparent;
}

.btn-blacklist:hover {
  background-color: #dc3545;
  color: #ffffff;
}

.btn-activate {
  background-color: #e8f5e9;
  color: #198754;
  border: 1px solid transparent;
}

.btn-activate:hover {
  background-color: #198754;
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
